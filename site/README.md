# RageShip landing page

This is a portable static site. It needs no build, dependencies, environment variables, or database.

## Preview

From the repository root:

```sh
python3 -m http.server 4173 --bind 127.0.0.1 --directory site
```

Open `http://127.0.0.1:4173/`. Try the garage example, the installation options, and the documentation links. The robot sequence is illustrative; the page does not run an agent.

## Deploy

Use `site/` as the publish directory with **no build command**. If your host takes uploaded files, upload the contents of `site/` (starting with `index.html`) rather than the repository root. Files use relative paths so that a preview can also run under a subpath. Once hosting works, attach your domain in your host dashboard and follow its DNS and HTTPS setup. Check HTTPS, the favicon, and the install and documentation links on a phone before sharing.

Source art lives under [the brand kit](../docs/brand.md). Keep the mirrored SVGs in `site/assets/` in sync when changing the mark or banner.
