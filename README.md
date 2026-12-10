# NFRP World

A RimWorld mod that brings the clans, bloodlines and techniques of the Naruto Forum Role-play (NFRP) archive into World of Naruto.

**Wiki:** https://cassiegiang.github.io/NFRP-World-Wiki/

Requires Harmony, Taran Magic Framework and World of Naruto (load in that order, then NFRP World). Giddy-Up is recommended for riding. RimWorld 1.7.

## This repository
- `docs/`: the wiki, a static site served by GitHub Pages. It is generated from the mod's own files.
- `wiki-src/`: the generator (`gen_wiki.py`), styles and the hand-written guides (`guides/*.md`, `home.md`).

To regenerate: `python3 wiki-src/gen_wiki.py <mod_src> docs` where `mod_src` holds the mod's `Defs/`, `Patches/`, `About/` and an `img/` folder of thumbnails made from `Textures/`.

For RimWorld 1.7, include the installed Kedōin and young tailed-beast definitions in that input. Copy the `*NF_Kedoin*.xml` patch files into `Patches/` and include the new jutsu and summon images under `img/` at their texture paths.

## Credits
The Kazeraikou clan was created by Marii from NFRP and is used with her permission. Technique and clan material from the Naruto Forum Role-play (NFRP) community archive. Built on World of Naruto and Taran Magic Framework.

## Catalog baseline (4 December 2026)

Refreshed through installed u706-local on RimWorld 1.7.5028 rev893. The input snapshot includes shared 1.6-directory content and 1.7 overrides, with the mod's XML patches applied before generation. Do not treat the historical folder name as 1.6 support. Static cards report authored XML; runtime rules and progression are described in the guides.

## Optional puppetry guide (10 December 2026)

`wiki-src/guides/57-puppetry.md` documents the separately supplied Puppetry Expansion test addon. Its designer/control mockups are under `wiki-src/mockups/`, with scoped behaviour/styles in `puppetry.js` / `puppetry.css` and art in `puppetry-assets/`. The generator copies these assets and adds the guide to navigation and search. The guide identifies the addon boundary and does not imply it is included in the main Workshop release. This focused update does not advance the u706 base-catalog baseline.
