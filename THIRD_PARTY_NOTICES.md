# Third-party notices

The bundled `skills/loop/references/deep-design/scripts/` visual review server is vendored
unchanged from [`obra/superpowers`](https://github.com/obra/superpowers)
at revision `5bf4e78011075bcfc0dc295f0724994cd123ee71` (v6.4.1 era, retrieved
2026-09-22), from `skills/brainstorming/scripts/` (`server.cjs`, `helper.js`,
`frame-template.html`, `start-server.sh`, `stop-server.sh`), MIT licensed.
Provenance and re-sync instructions live in
`skills/loop/references/deep-design/scripts/README.md`.

## Vendored interface design reference

`skills/loop/references/impeccable` repackages [`pbakaus/impeccable`](https://github.com/pbakaus/impeccable)
verbatim at `skill-v4.12.0` under Apache-2.0, with its upstream `LICENSE` and
`NOTICE.md`. Loop reads the original entry document as `impeccable.md`.

## Bundled component and motion references

The eight official [`greensock/gsap-skills`](https://github.com/greensock/gsap-skills)
documents at `aed9cfd3277740755f6bfc1155c7aa645403b760` are unchanged apart
from their paths: `skills/loop/references/deep-design/references/gsap-*.md` contains the
guidance, and `skills/loop/references/deep-design/assets/gsap-*.LICENSE` contains the original
MIT notices. No GSAP runtime code is bundled. The `impeccable` and GSAP pins
and per-file SHA-256 hashes are checked from `bundle-sources.json` by
`scripts/check-bundle.py`.

The adapted [`shadcn/ui`](https://github.com/shadcn-ui/ui) skill guidance,
rules, metadata, icons, evaluation prompts, and showcase helpers live under
`skills/loop/references/deep-design/`. They are sourced from upstream commit
`0e5b2e621a9ee4cf6a604bbe6c5c0d5b70561eb4` and retain the upstream
[MIT license](./skills/loop/references/deep-design/assets/shadcn.LICENSE).
See the [relocation notes](./skills/loop/references/deep-design/references/component-motion-provenance.md).

## UI workflow references

The UI workflow was informed by the installed
[`Davied-H/rebuild-ui-design`](https://github.com/Davied-H/rebuild-ui-design)
workflow, inspected on 2026-09-21. Its scope/research/preview/verification
responsibilities are re-expressed within deep-design and deep-build; its
source files are not vendored, and it is not a runtime dependency.

[`travisjneuman/.claude` ui-research](https://github.com/travisjneuman/.claude/tree/master/skills/ui-research)
is an optional independently installed research specialist. React Bits source
and assets remain governed by the [upstream license](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md).
No React Bits components or paid Agent Kit contents are bundled here.
