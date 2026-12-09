# Component and motion guidance provenance

These references replace the standalone global `gsap-*`, `react-bits` and `shadcn` entries. Read them on demand through deep-design's index, including during deep-build. Former skill names in vendor prose mean the matching sibling reference, not a skill invocation. Original frontmatter is retained as source metadata only; no migrated file is named `SKILL.md`.

## Source and relocation map

| Original location | Current location relative to deep-design | Source |
|---|---|---|
| `gsap-<topic>/SKILL.md` | `references/gsap-<topic>.md` | Installed from `nxxxsooo/loop`, `skills/vendor/gsap-<topic>/SKILL.md`; upstream guidance: https://github.com/greensock/gsap-skills |
| `gsap-<topic>/LICENSE` | `assets/gsap-<topic>.LICENSE` | Original MIT notices, retained separately for all eight topics |
| `react-bits/SKILL.md` | `references/react-bits.md` | Mingjian-maintained free-library integration guidance; no standalone lock record was present |
| `react-bits/references/*.md` | `references/react-bits-*.md` | Original official-sources and motion-quality references |
| `react-bits/agents/openai.yaml` | `assets/react-bits-openai.yaml` | Retired UI metadata, retained as provenance, not discovery configuration |
| `shadcn/SKILL.md` | `references/shadcn.md` | [`skills/shadcn/SKILL.md` at the upstream pin](https://github.com/shadcn-ui/ui/blob/0e5b2e621a9ee4cf6a604bbe6c5c0d5b70561eb4/skills/shadcn/SKILL.md) |
| `shadcn/{cli,customization,design-system,design-system-page,mcp,registry}.md` | `references/shadcn-<name>.md` | Upstream guidance with rebased links |
| `shadcn/rules/*.md` | `references/shadcn-<name>.md` | Upstream rules, flattened with rebased links |
| `shadcn/assets/*.png` | `assets/shadcn*.png` | Both upstream icons |
| `shadcn/assets/showcase/*` | `assets/shadcn-showcase/` | Stylesheet and TSX templates for the design system showcase |
| `shadcn/scripts/showcase-coverage.mjs` | `assets/shadcn-showcase/showcase-coverage.mjs` | On-demand showcase coverage helper |
| `shadcn/agents/openai.yml` | `assets/shadcn-openai.yml` | Retired UI metadata; icon paths rebased to retained icons |
| `shadcn/evals/evals.json` | `assets/shadcn-evals.json` | Original evaluation prompts and expectations |

Guidance bodies are preserved apart from rebased paths and Loop's routing and implementation boundaries. Retired UI metadata is historical, not an instruction to expose another skill. Deep-design's own `agents/openai.yaml` remains its active UI metadata.

## Source records and update boundaries

The nine historical installation records are preserved in [component-motion-installation-records.json](../assets/component-motion-installation-records.json). The June 4 shadcn installation's tree hash matches `skills/shadcn/` at [upstream commit `7c63c467`](https://github.com/shadcn-ui/ui/tree/7c63c467361dee9e20631b2999040912439b35d4/skills/shadcn). The separate `shadcn.bundledSnapshot` record pins the refreshed files to upstream `main` at commit `0e5b2e621a9ee4cf6a604bbe6c5c0d5b70561eb4`, including the root [MIT license](../assets/shadcn.LICENSE) from that revision. Loop's `bundle-sources.json` pins the eight unchanged GSAP documents and licenses. React Bits' live library sources and license remain in [its sources reference](react-bits-official-sources.md).

Refresh the bundled guidance deliberately from the recorded sources, preserving local routing and flat relative links. The references now ship with `deep-design` in the Loop bundle. Do not reinstall the retired standalone entries to refresh them.

## Runtime adaptations and inherited gaps

- shadcn's original entry used command-output injection for `npx shadcn@latest info --json`. A reference read cannot execute it. Run that read-only context command explicitly inside the target project with its package runner before using the guide; do not assume context was injected. Installation, preset changes and component writes still require implementation authority.
- The shadcn DESIGN.md workflow includes scaffolding and a full-library showcase. Use it to plan the theme and verification; scaffold and install only what the confirmed Build Contract calls for.
- shadcn's MCP reference documents optional tools; it does not install or authorize an MCP server.
- GSAP frameworks mentions upstream `examples/vue/` and `examples/nuxt/`. Neither example directory was present in the installed copy. They remain upstream pointers, not bundled runnable projects; consult the recorded upstream repository if examples are needed. This migration does not fabricate or fetch missing resources.
- Vendor API examples and performance claims are retained, not newly runtime-verified. Verify current APIs and actual animation behavior in the target application.
