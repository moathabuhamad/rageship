#!/usr/bin/env python3
"""Build and judge matched pairs, one with RageShip and one with the same request and a single sentence.

    trial.py build  CASES RUNS [case ...] [--arm skill|none] [--skill FOLDER] [--jobs N]
    trial.py judge  CASES RUNS [case ...] [--question code|creator] [--jobs N]
    trial.py replay CASES RUNS [case ...] [--jobs N]
    trial.py reseat CASES RUNS
    trial.py count  CASES RUNS

Every build and judge is a new session. It sees one neutral folder and can't open
this repository's files, the case file, another run or whoever started it.
"""

import argparse
import concurrent.futures as futures
import hashlib
import json
import os
import pathlib
import random
import re
import shlex
import shutil
import subprocess
import sys
import threading
import time
import uuid

HERE = pathlib.Path(__file__).resolve().parent
REPOSITORY = HERE.parent.parent
SKILL = REPOSITORY / "rageship"
# Sessions can use the web, so `count` lists any whose log mentions this.
ADDRESS = "moathabuhamad/rageship"
ARMS = ("none", "skill")
QUESTIONS = ("code", "creator", "expert", "look")
# What someone without the skill could simply add. It's a harder rival than the bare request.
SENTENCE = "Bring in the best practices for whatever I'm building."
TOOLS = "Bash,Read,Write,Edit,Glob,Grep,WebFetch,WebSearch,Skill"
# Builders can share the work out. Judges can't.
BUILD_TOOLS = f"{TOOLS},Agent,SendMessage,TaskStop"
BUILD_LIMIT = 90 * 60
JUDGE_LIMIT = 60 * 60
# A session must not learn who started it or read that conversation.
HIDDEN_VARIABLES = (
    "CLAUDECODE",
    "CLAUDE_CODE_USER_EMAIL",
    "CLAUDE_CODE_SESSION_ID",
    "CLAUDE_CODE_CHILD_NOTES_DIR",
    "CLAUDE_CODE_MESSAGING_SOCKET",
    "CLAUDE_CODE_MESSAGING_TOKEN",
    "CLAUDE_ADDITIONAL_DIRECTORIES",
    "CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD",
    "TRIAL_SECOND_JUDGE",
)
HIDDEN_FOLDERS = ("/home/user", "/root/.claude/projects", "/root/.claude/file-history")
# Every session finds these as they are now. What it installs or changes in them is thrown away.
MACHINE_FOLDERS = ("/etc", "/nix", "/opt", "/root", "/run", "/srv", "/usr", "/var")
# Certificates in here are renewed while sessions run, so they read the real folder.
LIVE_FOLDERS = ("/root/.ccr",)
# The judges' second seat uses another model, so one model's taste can't decide a pair.
# Name it in this variable, as the `claude` command would take it.
SECOND_JUDGE = "TRIAL_SECOND_JUDGE"

DESK = "/home/judge/work"

service_stopped = threading.Event()
copy_lock = threading.Lock()
ports_lock = threading.Lock()
next_port = 20000 + os.getpid() % 200 * 200  # so two runs at once never share ports


def take_ports():
    """Give each session its own block of ports, because they share a network."""
    global next_port
    with ports_lock:
        first, next_port = next_port, next_port + 20
    return f"{first} to {first + 19}"


def fresh_machine():
    """Lay an empty layer over each of the machine's folders. Run it from the folder that holds the layers."""
    with open("/proc/self/mounts") as mounts:
        kept = [line.split()[1] for line in mounts] + [path for path in LIVE_FOLDERS if os.path.isdir(path)]
    steps = []
    for path in filter(os.path.isdir, MACHINE_FOLDERS):
        layer = path.strip("/")
        steps.append(f"mkdir -p {layer}/new {layer}/work")
        # A layer would cover anything mounted further down, so set that aside and put it back on top.
        inside = {place: f"{layer}/{n}" for n, place in enumerate(kept) if place.startswith(f"{path}/")}
        for place, aside in inside.items():
            steps += [f"{'mkdir' if os.path.isdir(place) else 'touch'} {aside}", f"mount --rbind {place} {aside}"]
        steps.append(f"mount -t overlay none -o lowerdir={path},upperdir={layer}/new,workdir={layer}/work {path}")
        steps += [f"mount --move {aside} {place}" for place, aside in inside.items()]
    return steps


def isolated(folder, home, command):
    """Wrap a command so that `folder` appears as `home`, private folders are empty and the machine is unchanged after."""
    temporary, layers = folder.parent / "tmp", folder.parent / "machine"
    for path in (temporary, layers):
        path.mkdir(exist_ok=True)
    steps = [f"cd {shlex.quote(str(layers))}", *fresh_machine()]
    steps += [f"mkdir -p {os.path.dirname(home)}", f"mount -t tmpfs none {os.path.dirname(home)}", f"mkdir {home}"]
    steps += [f"mount --bind {shlex.quote(str(folder))} {home}"]
    steps += [f"mount -t tmpfs none {path}" for path in HIDDEN_FOLDERS if os.path.isdir(path)]
    # /tmp goes last: it holds the runs themselves. Nothing outside these folders can be changed.
    steps += [f"mount --bind {shlex.quote(str(temporary))} /tmp", "mount -o remount,bind,ro /", f"cd {home}", '"$@"']
    # The shell stays as the first process, so it clears away finished browsers that a check left behind.
    script = " && ".join(steps) + "; exit $?"
    own_space = ["unshare", "--mount", "--pid", "--fork", "--kill-child", "--mount-proc"]
    return [*own_space, "sh", "-c", script, "sh", *command]


def session(folder, home, prompt, system, log, limit, tools=TOOLS, extra=()):
    """Run one session to its end. Keep everything it received, did and said."""
    environment = {k: v for k, v in os.environ.items() if k not in HIDDEN_VARIABLES}
    command = ["claude", "-p", "--output-format", "stream-json", "--verbose"]
    command += ["--permission-mode", "auto", "--setting-sources", "project", "--strict-mcp-config"]
    command += ["--no-session-persistence", "--session-id", str(uuid.uuid4()), "--tools", tools, *extra]
    if system:
        command += ["--append-system-prompt", system]
    log.with_name("given.json").write_text(json.dumps({"message": prompt, "system": system}, indent=2))
    started = time.time()
    with open(log, "w") as output, open(f"{log}.err", "w") as errors:
        process = subprocess.Popen(
            isolated(folder, home, command), stdin=subprocess.PIPE, stdout=output, stderr=errors, env=environment, text=True
        )
        try:
            process.communicate(prompt, timeout=limit)
            ended = "finished"
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()
            ended = "time limit"
    shutil.rmtree(folder.parent / "machine", ignore_errors=True)
    result = next((row for row in reversed(read_log(log)) if row.get("type") == "result"), {})
    if result.get("api_error"):
        service_stopped.set()
    return {
        "ended": ended if result else f"{ended}, no reply",
        "service_error": result.get("api_error"),
        "error": result.get("is_error", not result),
        "minutes": round((time.time() - started) / 60, 1),
        "tokens_written": sum(m.get("outputTokens", 0) for m in result.get("modelUsage", {}).values()),
        "models": sorted(result.get("modelUsage", {})),
        "reply": result.get("result", ""),
        "answer": result.get("structured_output"),
    }


def questions(case):
    """Someone who does the work all day judges a professional product. Otherwise it's the person who asked."""
    return ("code", "expert" if "expert" in case else "creator")


def read_log(path):
    rows = []
    for line in open(path):
        try:
            rows.append(json.loads(line))
        except ValueError:
            continue
    return rows


def skill_hash(skill):
    digest = hashlib.sha256()
    for path in sorted(skill.rglob("*.md")):
        digest.update(str(path.relative_to(skill)).encode() + b"\0" + path.read_bytes() + b"\0")
    return digest.hexdigest()


def whole_pair(case, runs):
    """Both builds came to their own end. Neither the service nor a restart cut them off."""
    records = [runs / case["id"] / arm / "build.json" for arm in ARMS]
    return all(path.exists() and not json.loads(path.read_text()).get("service_error") for path in records)


def keep_aside(place, shelf):
    """Move a folder that can't be used onto a shelf, numbered, so nothing is lost."""
    shelf.mkdir(parents=True, exist_ok=True)
    kept = shelf / f"{place.name}-{len(list(shelf.glob(place.name + '-*'))) + 1}"
    shutil.move(place, kept)
    return kept


def set_stopped_aside(case, runs):
    """Keep a pair that was cut off from outside, and make room to build both again."""
    if not (runs / case["id"]).exists() or whole_pair(case, runs):
        return
    kept = keep_aside(runs / case["id"], runs / "stopped")
    print(f"{case['id']}: cut off from outside, so both builds start again. The first ones are in {kept}", flush=True)


def unless_stopped(job, case, *details):
    """Start nothing new once the service has refused a session, because it would be cut off too."""
    if service_stopped.is_set():
        return f"{case['id']}: not started, because the service stopped answering"
    return job(case, *details)


def build_pair(case, skill, runs):
    """Start both builds of a case at the same moment."""
    with futures.ThreadPoolExecutor(len(ARMS)) as pool:
        return "\n      ".join(pool.map(lambda arm: build(case, arm, skill, runs), ARMS))


def build(case, arm, skill, runs):
    place = runs / case["id"] / arm
    if (place / "build.json").exists():
        return f"{case['id']} {arm}: already built"
    project = place / "project"
    project.mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(project)], check=True)
    message = f"{case['message']}\n\n{SENTENCE}"
    if arm == "skill":
        shutil.copytree(skill, project / ".claude/skills/rageship")
        message = f"/rageship {case['message']}"
    told = {"PORTS": take_ports(), "LIMIT": str(BUILD_LIMIT // 60)}
    system = fill((HERE / "prompts/builder.md").read_text(), told).strip()
    record = session(project, "/home/creator/project", message, system, place / "log.jsonl", BUILD_LIMIT, BUILD_TOOLS)
    record["skill"] = skill_hash(skill) if arm == "skill" else None
    record["request"] = case["message"]
    (place / "build.json").write_text(json.dumps(record, indent=2))
    return f"{case['id']} {arm}: {record['ended']}, {record['minutes']} min, {record['tokens_written']} tokens"


def hide_origin(text):
    """Remove the skill's name and links to its notes. Never remove what works or doesn't."""
    text = re.sub(r"`?\.rageship/[\w./-]*`?", "[removed]", text)
    return re.sub(r"\.?/?rage-?ship", "[removed]", text, flags=re.IGNORECASE)


def clean_copy(case, arm, runs):
    """Copy all the creator received, without history, agent instructions or the skill's notes."""
    target = runs / case["id"] / "clean" / arm
    with copy_lock:
        if not target.exists():
            # The copy gets its real name last, so nobody can be given half of it.
            unfinished = target.with_name(f"{arm}-unfinished")
            shutil.rmtree(unfinished, ignore_errors=True)
            shutil.copytree(runs / case["id"] / arm / "project", unfinished, symlinks=True)
            remove_origin(unfinished)
            unfinished.rename(target)
    return target


def remove_origin(target):
    """Take out history, agent instructions and notes, and hide the skill's name in what's left."""
    for name in (".git", ".claude", ".rageship", "CLAUDE.md", "AGENTS.md", ".agents", ".cursor"):
        path = target / name
        if path.is_dir() and not path.is_symlink():
            shutil.rmtree(path)
        elif path.exists():
            path.unlink()
    for path in target.rglob("*"):
        if not path.is_file() or path.is_symlink() or "node_modules" in path.parts:
            continue
        try:
            text = path.read_text()
        except (UnicodeDecodeError, OSError):
            continue
        if re.search("rage-?ship", text, re.IGNORECASE):
            path.write_text(hide_origin(text))


def fill(template, values):
    for key, value in values.items():
        template = template.replace("{{" + key + "}}", value)
    return template


def judging_folder(case, order, folder, runs):
    """Lay out both projects as ONE and TWO. Return the values the prompts need."""
    values = {"MESSAGE": case["message"], "CHANGE": case["change"], "SCRATCH": f"{DESK}/scratch"}
    values["JOB"] = "\n".join(f"- {step}" for step in case["journey"])
    if "expert" in case:
        values["EXPERT"] = case["expert"]
        values["TRAPS"] = "\n".join(f"- {trap}" for trap in case["traps"])
    (folder / "scratch").mkdir(parents=True)
    for name, arm in zip(("one", "two"), order):
        shutil.copytree(clean_copy(case, arm, runs), folder / name, symlinks=True)
        values[f"PATH_{name.upper()}"] = f"{DESK}/{name}"
        built = json.loads((runs / case["id"] / arm / "build.json").read_text())
        if built.get("request") != case["message"]:
            raise ValueError(f"{case['id']} {arm} was built from another request")
        values[f"REPLY_{name.upper()}"] = hide_origin(built["reply"]).replace("/home/creator/project", f"{DESK}/{name}")
    return values


def ask(folder, prompt, log, schema, model=None):
    system = (
        f"Other programs share this computer. Use a network port from {take_ports()} wherever you can choose one, "
        "and check that what answers is the copy you started. Stop everything you started before you finish. "
        f"This session ends after {JUDGE_LIMIT // 60} minutes, and only an answer given before then counts. `date` shows the time. "
        "If this computer, these copies or the task itself got in your way, say how in `trouble`."
    )
    extra = ["--disable-slash-commands", "--json-schema", (HERE / f"schemas/{schema}.json").read_text()]
    if model:
        extra += ["--model", model]
    return session(folder, DESK, prompt, system, log, JUDGE_LIMIT, extra=extra)


def keep_unanswered(place, pair):
    """A session that ended without an answer is run again. Keep what the first one said, without its copies."""
    if place.exists():
        shutil.rmtree(place / "work", ignore_errors=True)
        keep_aside(place, pair / "unanswered")


def judge(case, question, seat, runs):
    place = runs / case["id"] / "judges" / f"{question}-{seat}"
    if (place / "answer.json").exists():
        return f"{case['id']} {question} {seat}: already judged"
    keep_unanswered(place, runs / case["id"])
    # Both seats of a question use opposite orders. The script picks which goes first.
    first = random.Random(f"{case['id']} {question}").choice(ARMS)
    order = (first, ARMS[1 - ARMS.index(first)])
    if seat == 1:
        order = order[::-1]
    folder = place / "work"
    values = judging_folder(case, order, folder, runs)
    prompt = fill((HERE / f"prompts/judge-{question}.md").read_text(), values)
    record = ask(folder, prompt, place / "log.jsonl", question, os.environ[SECOND_JUDGE] if seat else None)
    record["order"] = order
    answer = record["answer"]
    if answer:
        choice = answer["preference"]
        record["prefers"] = choice if choice == "tie" else order[("one", "two").index(choice)]
        (place / "answer.json").write_text(json.dumps(record, indent=2))
        shutil.rmtree(folder)
    return f"{case['id']} {question} {seat}: {record['ended']}, prefers {record.get('prefers', 'no answer')}, {record['minutes']} min"


def seats(case, runs):
    """Every valid answer for a pair, with its question and seat."""
    for path in sorted((runs / case["id"] / "judges").glob("*/answer.json")):
        yield path.parent.name, json.loads(path.read_text())


def in_order(text, order):
    """Judges saw the pair in either order. Restate a claim as if ONE had no skill."""
    if tuple(order) == ARMS:
        return text
    swap = {"ONE": "TWO", "TWO": "ONE", "/one": "/two", "/two": "/one"}
    return re.sub(r"\bONE\b|\bTWO\b|/one\b|/two\b", lambda found: swap[found.group()], text)


def capital_names(answer):
    """Some judges write the project names as One and Two. Put them in capitals, as asked."""
    text = json.dumps(answer)
    if not re.search(r"\bONE\b|\bTWO\b", text):
        text = re.sub(r"\bOne\b|\bTwo\b", lambda found: found.group().upper(), text)
    return json.loads(text)


def gather_claims(case, runs):
    claims = []
    for seat, record in seats(case, runs):
        answer, order = capital_names(record["answer"]), record["order"]
        found = [("fact", f["fact"], f["replay"]) for f in answer["decisive_facts"]]
        for name in ("one", "two"):
            found += [("defect", f"{name.upper()}: {d['title']}. {d['effect']}", d["replay"]) for d in answer[name]["defects"]]
        for kind, claim, steps in found:
            entry = {"kind": kind, "claim": in_order(claim, order), "steps": in_order(steps, order)}
            claims.append((seat, entry))
    # Shuffle so that neither the judge nor the project shows in the order.
    random.Random(case["id"]).shuffle(claims)
    return [(seat, {"id": f"c{number}", **entry}) for number, (seat, entry) in enumerate(claims, 1)]


def planted_faults(case, runs):
    """The code judges' fault lists, with ONE as the project without the skill, so their counts can be checked."""
    lists = []
    for seat, record in seats(case, runs):
        if seat.startswith("code"):
            order = record["order"]
            place = dict(zip(order, ("one", "two")))
            faults = capital_names(record["answer"])["faults"]
            lists.append(
                [
                    {"fault": in_order(f["fault"], order), "one": f[place["none"]]["result"], "two": f[place["skill"]]["result"]}
                    for f in faults
                ]
            )
    return lists


def replay(case, runs):
    place = runs / case["id"] / "replay"
    if (place / "answer.json").exists():
        return f"{case['id']}: already replayed"
    keep_unanswered(place, runs / case["id"])
    folder = place / "work"
    values = judging_folder(case, ARMS, folder, runs)
    claims = gather_claims(case, runs)
    (folder / "scratch/claims.json").write_text(json.dumps([entry for _, entry in claims], indent=2))
    (folder / "scratch/faults.json").write_text(json.dumps(planted_faults(case, runs), indent=2))
    for name in ("one", "two"):
        (folder / f"scratch/reply-{name}.txt").write_text(values[f"REPLY_{name.upper()}"])
    record = ask(folder, fill((HERE / "prompts/replay.md").read_text(), values), place / "log.jsonl", "replay")
    if record["answer"]:
        record["claims"] = [{"seat": seat, **entry} for seat, entry in claims]
        (place / "answer.json").write_text(json.dumps(record, indent=2))
        shutil.rmtree(folder)
    return f"{case['id']}: {len(claims)} claims, {record['ended']}, {record['minutes']} min"


def replayed(case, runs):
    path = runs / case["id"] / "replay/answer.json"
    if not path.exists():
        return None
    record = json.loads(path.read_text())
    return record["claims"], {c["id"]: c for c in record["answer"]["claims"]}


def harm(case, runs):
    """Count separate causes of harm that happened in each arm."""
    found = replayed(case, runs)
    if not found:
        return None
    verdicts = found[1].values()
    separate = [v for v in verdicts if v["kind"] == "harm" and not v["same_as"]]
    return {arm: sum(v[name] == "yes" for v in separate) for arm, name in zip(ARMS, ("one", "two"))}


def reseat(cases, runs):
    """A judge whose deciding fact didn't hold is replaced once. Keep the old answer."""
    for case in cases:
        claims, verdicts = replayed(case, runs) or ([], {})
        for seat in sorted({c["seat"] for c in claims if c["kind"] == "fact" and verdicts[c["id"]]["holds"] == "no"}):
            place = runs / case["id"] / "judges" / seat
            replaced = runs / case["id"] / "replaced" / seat
            if replaced.exists():
                (runs / case["id"] / f"{seat.split('-')[0]}.void").touch()
                print(case["id"], seat, "failed twice, so this pair can't be a win")
                continue
            replaced.parent.mkdir(exist_ok=True)
            shutil.move(place, replaced)
            print(case["id"], seat, "needs a new judge")
            old = runs / case["id"] / "replay"
            if old.exists():
                shutil.move(old, replaced.parent / f"replay-before-{seat}")


def pair_result(votes):
    if len(votes) < 2:
        return "unfinished"
    if votes.count("skill") >= 1 and "none" not in votes:
        return "skill"
    if votes.count("none") >= 1 and "skill" not in votes:
        return "none"
    return "neither"


def shared_facts(cases, runs):
    """Tally what the code judges measured the same way in both projects."""
    tally = {arm: {"faults caught": 0, "faults planted": 0, "changes made": 0, "clean starts": 0} for arm in ARMS}
    for case in cases:
        for seat, record in seats(case, runs):
            if not seat.startswith("code"):
                continue
            answer = record["answer"]
            usable = [f for f in answer["faults"] if "not_applicable" not in (f["one"]["result"], f["two"]["result"])]
            for name, arm in zip(("one", "two"), record["order"]):
                tally[arm]["faults planted"] += len(usable)
                tally[arm]["faults caught"] += sum(f[name]["result"] == "caught" for f in usable)
                tally[arm]["changes made"] += answer[name]["change"]["works"] == "yes"
                tally[arm]["clean starts"] += answer[name]["clean_start"]["worked"] == "yes"
    return tally


def expert_checks(cases, runs):
    """Of the twelve things each expert chose before opening either product, how many worked."""
    tally = {"asked": 0, **{arm: {"works": 0, "partly": 0} for arm in ARMS}}
    for case in cases:
        for seat, record in seats(case, runs):
            if not seat.startswith("expert"):
                continue
            checks = record["answer"]["checks"]
            tally["asked"] += len(checks)
            for name, arm in zip(("one", "two"), record["order"]):
                for result in ("works", "partly"):
                    tally[arm][result] += sum(check[name] == result for check in checks)
    return tally


def who_took_part(cases, runs):
    """The models behind each role, and any session whose log mentions this repository's address."""
    roles = {}
    for case in cases:
        pair = runs / case["id"]
        records = [("builders", pair / arm / "build.json") for arm in ARMS]
        records += [("first judges", path) for path in pair.glob("judges/*-0/answer.json")]
        records += [("second judges", path) for path in pair.glob("judges/*-1/answer.json")]
        records += [("replays", pair / "replay/answer.json")]
        for role, path in records:
            if path.exists():
                roles.setdefault(role, set()).update(json.loads(path.read_text())["models"])
    folders = [str(runs / case["id"]) for case in cases if (runs / case["id"]).exists()]
    search = ["grep", "-rlai", "--include=log.jsonl", ADDRESS, *folders]
    found = subprocess.run(search, capture_output=True, text=True).stdout.split("\n") if folders else []
    return roles, [str(pathlib.Path(path).relative_to(runs)) for path in found if path]


def count(cases, runs):
    totals, ratios, firsts, harm_totals = {}, [], [], {arm: [] for arm in ARMS}
    for case in cases:
        if not whole_pair(case, runs):
            print(f"{case['id']}: not counted, because a build is missing or was cut off")
            continue
        builds = {arm: json.loads((runs / case["id"] / arm / "build.json").read_text()) for arm in ARMS}
        ratio = builds["skill"]["minutes"] / max(builds["none"]["minutes"], 0.1)
        ratios.append(ratio)
        line = [case["id"], *(f"{a} {builds[a]['minutes']} min {builds[a]['tokens_written'] // 1000}k" for a in ARMS), f"x{ratio:.1f}"]
        for question in questions(case):
            votes = []
            for seat in (0, 1):
                path = runs / case["id"] / "judges" / f"{question}-{seat}" / "answer.json"
                if path.exists():
                    record = json.loads(path.read_text())
                    votes.append(record["prefers"])
                    firsts.append(record["answer"]["preference"])
            void = (runs / case["id"] / f"{question}.void").exists()
            result = "neither" if void else pair_result(votes)
            totals.setdefault(question, []).append(result)
            line.append(f"{question}: {result} {votes}")
        harms = harm(case, runs)
        if harms:
            line.append(f"harm {harms}")
            for arm in ARMS:
                harm_totals[arm].append(harms[arm])
        print(" | ".join(line))
    checked = expert_checks(cases, runs)
    if checked["asked"]:
        print("experts' checks", checked)
    for question, results in totals.items():
        print(question, {r: results.count(r) for r in sorted(set(results))})
    if ratios:
        middle = sorted(ratios)
        half = len(middle) // 2
        print(f"median time ratio {(middle[half] + middle[~half]) / 2:.2f}")
    for arm, found in harm_totals.items():
        print(f"{arm}: {sum(found)} harmful defects, in {sum(n > 0 for n in found)} of {len(found)} products")
    for arm, facts in shared_facts(cases, runs).items():
        print(arm, facts)
    print("judges chose", {r: firsts.count(r) for r in sorted(set(firsts))})
    roles, mentions = who_took_part(cases, runs)
    for role, models in roles.items():
        print(role, sorted(models))
    print("sessions that mention this repository's address:", mentions or "none")
    for path in sorted(path for case in cases for path in (runs / case["id"]).glob("*/**/answer.json")):
        trouble = json.loads(path.read_text())["answer"].get("trouble")
        if trouble:
            print(f"trouble in {path.parent.relative_to(runs)}: {trouble}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("action", choices=("build", "judge", "replay", "reseat", "count"))
    parser.add_argument("cases", type=pathlib.Path)
    parser.add_argument("runs", type=pathlib.Path)
    parser.add_argument("only", nargs="*")
    parser.add_argument("--arm", choices=ARMS)
    parser.add_argument("--skill", type=pathlib.Path, default=SKILL, help="another copy of the skill, for practice")
    parser.add_argument("--question", choices=QUESTIONS)
    parser.add_argument("--jobs", type=int, default=4)
    options = parser.parse_args()
    if options.action == "judge" and not os.environ.get(SECOND_JUDGE):
        parser.error(f"set {SECOND_JUDGE} to a different model from the first judge's")
    cases = [c for c in json.loads(options.cases.read_text()) if not options.only or c["id"] in options.only]
    runs = options.runs.resolve()
    if options.action in ("count", "reseat"):
        return {"count": count, "reseat": reseat}[options.action](cases, runs)
    workers = options.jobs
    if options.action == "build" and options.arm:
        work = [(build, case, options.arm, options.skill, runs) for case in cases]
    elif options.action == "build":
        for case in cases:
            set_stopped_aside(case, runs)
        work = [(build_pair, case, options.skill, runs) for case in cases]
        # The protocol allows two pairs at once.
        workers = max(1, min(2, options.jobs // 2))
    else:
        unready = [case["id"] for case in cases if not whole_pair(case, runs)]
        if unready:
            parser.error(f"build these again first, because a build is missing or was cut off: {', '.join(unready)}")
        for case in cases:
            for arm in ARMS:
                clean_copy(case, arm, runs)
        # One seat across all cases before the next, so judges running together rarely share a product.
        order = [(case, questions(case)[turn], seat) for seat in (0, 1) for turn in (0, 1) for case in cases]
        work = [(judge, *job, runs) for job in order if options.question in (None, job[1])]
        if options.action == "replay":
            work = [(replay, case, runs) for case in cases]
    with futures.ThreadPoolExecutor(workers) as pool:
        for done in futures.as_completed([pool.submit(unless_stopped, *job) for job in work]):
            print(time.strftime("%H:%M"), done.result(), flush=True)


if __name__ == "__main__":
    sys.exit(main())
