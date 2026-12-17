# Security policy

The current release is the supported line. RageShip includes local validators, an optional verification runner and an [optional Claude plugin](docs/claude-code.md). Its pattern scan misses many kinds of secrets. Use a dedicated scanner, protected release jobs and host-enforced isolation. Run only trusted, reviewed tests in a restricted environment. Dependency audits may transmit package metadata. A local report can be forged. Check original artifacts, approval and access independently.

Use GitHub's **Security → Report a vulnerability** option if private vulnerability reporting is enabled. If it is unavailable, contact the repository owner privately through a method you already have. Do not file a public issue with sensitive details, secrets, or information that would expose another project.

Include the version or commit, the affected file or workflow, what was observed, its impact, and any safe evidence. Use synthetic data, remove credentials and personal information, and avoid testing live systems without authorization.
