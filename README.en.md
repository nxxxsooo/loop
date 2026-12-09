<p align="right"><a href="./README.md">中文说明</a></p>

<p align="center">
  <img src="./assets/grill-loop-cover.jpg" alt="A seafoam cord threads four graphite shapes into one continuously running loop" width="100%">
</p>

<h1 align="center">loop</h1>

<p align="center"><strong>One trigger. Three deep loops. A verified result.</strong></p>

<p align="center">
  <a href="#install"><img src="https://img.shields.io/badge/install-skills.sh-111820?style=flat-square" alt="Install with skills.sh"></a>
  <a href="https://github.com/nxxxsooo/loop/releases"><img src="https://img.shields.io/github/v/release/nxxxsooo/loop?style=flat-square&color=5eead4" alt="Latest release"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-5eead4?style=flat-square" alt="MIT License"></a>
</p>

`loop` is a persistent product-work orchestrator: one trigger starts a run where ordinary replies continue the active child, and artifact readiness moves the task from idea to verified result. `loop` implicitly takes the complete lifecycle without being named. Its reorientation mode explains active work and controls continuation across workflows, without creating a second durable plan.

In OpenCode, a loop build registers its endpoint as the built-in `/goal`. OpenCode's reviewer keeps the session going until visible evidence shows the endpoint is met. Reorientation pauses the goal; stopping or changing tasks clears it.

```text
idea -> deep-grill -> Product Brief
     -> deep-design -> Build Contract
     -> deep-build -> verified result
```

## Install

Install `loop`, the single skill in this repository. All bundled modes and references come with it:

```bash
npx skills@latest add nxxxsooo/loop
```

For a fast global install:

```bash
npx skills@latest add nxxxsooo/loop -g -y
```

The [standalone deep-grill repository](https://github.com/nxxxsooo/deep-grill) distributes idea discovery and adversarial review independently from the same source:

```bash
npx skills@latest add nxxxsooo/deep-grill --skill deep-grill -g -y
```

Ask to take an idea through design and implementation, or explicitly use `$loop` to begin the product lifecycle:

> Use $loop to take this idea through design and build.

Ordinary replies continue the active mode. For a single stage, ask directly, for example “Grill me on this plan” or “Implement this confirmed Build Contract.” Loop follows that mode through its endpoint without starting the full lifecycle or setting a native goal.

## Loop and its bundled modes

[Loop](./skills/loop/SKILL.md) coordinates the product lifecycle and handles reorientation. It reads these references as needed:

- [Deep Grill](./skills/loop/references/deep-grill/deep-grill.md) clarifies ideas and pressure-tests plans until the Product Brief or audit verdict is confirmed.
- [Deep Design](./skills/loop/references/deep-design/deep-design.md) turns product intent into a confirmed Build Contract. Its [reference index](./skills/loop/references/deep-design/deep-design.md#on-demand-component-and-motion-guidance) includes eight official GSAP topics from `greensock/gsap-skills`, plus React Bits and shadcn guidance.
- [Deep Build](./skills/loop/references/deep-build/deep-build.md) implements and verifies a confirmed Build Contract.
- [Impeccable](./skills/loop/references/impeccable/impeccable.md), bundled verbatim from `pbakaus/impeccable`, supplies interface design, critique, audit, animation, and polish.

[`bundle-sources.json`](./bundle-sources.json) records upstream commits and file hashes for Impeccable and the GSAP guidance and licenses. `scripts/check-bundle.py` verifies them.

## `?` and `$what`: explain, then continue

During any active workflow, send exactly:

```text
?
```

or explicitly invoke `$what` (`@what` in OpenCode). These select loop's reorientation mode, which pauses the current action and explains the last confirmed point, current workflow and step, changed artifacts, why the state matters, and the pending next action. A normal sentence that merely contains `?` does not trigger it. With no resumable task, it asks which task to orient around.

In [OpenCode Annotate](https://github.com/nxxxsooo/opencode-annotate), select a passage and press **what?** to mark it. Attached reorientation instructions select the same loop mode: it explains each marked passage in plain language, with an example where it helps, before any pending work continues.

After explaining active work, loop waits for `Continue` (recommended), `Adjust next action`, or `Stop`; it executes the pending action only after `Continue`. When the client's native question interface is callable, it uses localized native UI. Otherwise it immediately presents the same concise localized choices in the current mode. It never asks you to switch to Plan mode merely to answer or continue.

## Native questions

`deep-grill` and `deep-design` use the client's native question tool for material decisions you own. If the current mode has no question tool or you prefer prose, they ask the same concise question in your language without asking you to switch modes. The pending decision and recommendation stay the same, and an ordinary reply continues the same decision tree.

## Specification and design

`deep-design` owns the complete specification and design process. Focused TDD, debugging, review, or verification methods may support a build slice, without creating a second durable plan. An active relevant OpenSpec change is the sole physical Build Contract and task state; merely having OpenSpec installed or initialized does not create one. Create or use a new change only when the user explicitly requests it or the work is durable, multi-session, cross-component, migratory, security-sensitive, architecturally consequential, or needs a maintained handoff record.

The active child calls domain, architecture, frontend, testing, and delivery specialists as needed; the user does not manage internal routing.

`deep-design` orchestrates the design process and produces the Build Contract. `impeccable` supplies interface design, review, and polish, feeding decisions into that same contract. `design-taste-frontend` is retired: it is no longer a default specialist, dependency, or bundled skill.

### UI design and rebuilds

`deep-design` covers new UI, partial redesigns, and complete rebuilds: confirm scope and preserved behavior, choose product/UI/both/no external research, review actual visual evidence with per-reference feedback, run visual choices through a local browser live review loop when the environment permits, settle direction, and choose whether to preview first. Existing approvals are reused; backend-only tasks skip this branch.

Use independently installed `ui-research` when available for research methods. Read the bundled React Bits references for free motion discovery, the shadcn references for shadcn/ui projects, and the relevant GSAP topics when the Build Contract selects GSAP. Reference quotas, paid pages, and client-specific modes are not extra gates. The former `rebuild-ui-design` workflow is integrated. `impeccable` supplies methods for new interface design and improvements; `deep-build` owns production implementation.

All decisions feed one Build Contract. `deep-build` owns real pages, browser interactions, and screenshot verification; broad rebuilds review a representative end-to-end slice before migrating the rest. Preview revisions do not count as approval, and component research does not authorize installation.

See the [UI workflow](skills/loop/references/deep-design/references/ui-design-workflow.md) and [visual evidence](skills/loop/references/deep-design/references/visual-evidence.md) methods.

## The complete loop contract

This excerpt stays in exact sync with [`skills/loop/SKILL.md`](./skills/loop/SKILL.md):

<!-- loop-skill-body:start -->
> # Loop
>
> ## Select The Mode
>
> Use **build mode** for end-to-end product work as defined below. Use **reorientation mode** for an entire trimmed `?` message, explicit `$what` or `@what` invocation, an explicit request for loop's reorientation mode, attached reorientation instructions, or a request to re-orient after not understanding the current update. An ordinary question merely containing `?` does not trigger it.
>
> Reorientation takes precedence over automatic progression, including inside an active child or a non-product workflow. Read `references/reorientation.md` before responding, especially for attached review feedback with `what?` annotations. Explain those passages first, pause the pending action, and wait for an explicit continuation choice. This mode neither starts a product build loop nor replaces the current workflow or its state.
>
> ## Single-Stage Mode
>
> For a request limited to one stage, including a named mode, read the matching reference and follow it through its own endpoint. Use the requested deliverable to distinguish Build Contract and UI planning from direct frontend work. Keep ordinary replies in that mode while its work is active. Start no persistent build loop and set no native goal for single-stage work.
>
> - `references/deep-grill/deep-grill.md`: grill me, clarify an idea, finish a Product Brief, or pressure-test or audit a plan or decision.
> - `references/deep-design/deep-design.md`: design or refine a Build Contract, plan new UI or a UI rebuild, or answer a GSAP, React Bits, or shadcn question.
> - `references/deep-build/deep-build.md`: implement and verify a confirmed Build Contract.
> - `references/impeccable/impeccable.md`: design, redesign, critique, audit, polish, or animate a frontend directly outside the product lifecycle. Resolve its links, playbooks, and launcher relative to `references/impeccable/` in this skill. In the upstream instructions, use `impeccable.md` as the entry document and its sibling `scripts/impeccable` (or `scripts/impeccable.cmd` on Windows) for commands shown with the original install path. Keep the working directory at the target project.
>
> ## Build Mode
>
> Own progression. Follow the bundled child methods to route the active product task through three artifact contracts:
>
> ```text
> deep-grill -> confirmed Product Brief
> deep-design -> confirmed Build Contract
> deep-build -> verified result
> ```
>
> ## Keep The Loop Active
>
> A fresh build loop starts when the user invokes `loop` for product progression or wants a product idea, feature, app, or tool built end to end across more than one stage. Single-stage requests and small fixes stay with the matching child or ordinary work. After that, treat every ordinary reply as a continuation of the same loop until the goal is achieved, the user stops, the user clearly changes tasks, or further work requires authority outside the original request. A reorientation trigger pauses this progression until the user explicitly resumes it. The user does not need to name `loop` or any child again.
>
> Resume the current child while its output contract is incomplete. When its artifact is confirmed, select the next child from artifact readiness without asking the user to nominate a skill or choose a route. State the transition briefly and continue in the same response when the next action is already authorized. Artifact readiness chooses the child; it does not expand the user's authority or the requested endpoint.
>
> ## Route By Artifact Readiness
>
> - Read `references/deep-grill/deep-grill.md` and follow it when no confirmed Product Brief exists or root product intent is unresolved. Discovery mode produces the Product Brief; audit mode may finish without advancing when an audit is the whole request.
> - Read `references/deep-design/deep-design.md` and follow it when the Product Brief is confirmed but no confirmed Build Contract exists.
> - Read `references/deep-build/deep-build.md` and follow it when the Build Contract is confirmed and implementation is authorized.
> - Resume the same child when its contract is incomplete, even after a mode switch, clarification, or ordinary user answer.
> - Return an invalidated artifact to the child that produces it. A root product contradiction returns to `deep-grill`; a material behavior, interface, task, or verification gap returns to `deep-design`.
>
> The active child selects any domain, architecture, research, interface, visual-design, testing, deployment, or other specialist it needs. The user does not manage internal routing.
>
> ## Preserve One Source Of State
>
> Carry the goal, current child, confirmed artifacts, constraints, authority, and evidence through the conversation and artifact references. For sustained work, use the active client's native goal or plan mechanism when available. Do not create duplicate workflow state, custom gates, hooks, or background processes.
>
> ## Set The Native Goal
>
> When a build loop starts, register its requested endpoint as the client's native goal without asking, and state the goal in one line. The goal holds the endpoint, never the child route or artifact state. In OpenCode, set it on the current session from the shell:
>
> ```sh
> opencode api post "/api/session/$OPENCODE_SESSION_ID/command" -d '{"name":"goal","text":"<objective>","delivery":"steer"}'
> ```
>
> Write the objective in the user's language, under 4000 characters: the endpoint, the project, authority limits (for example no deploy or publish), and observable done-when evidence. The same call with `text` set to `pause`, `resume`, or `clear` controls the goal; an empty `text` returns its status inside a `CommandExecutionError`, which is a status report rather than a session failure. OpenCode's reviewer judges completion from visible evidence after each turn and keeps the session going until then, so show verification output.
>
> - Check status first and skip setting a goal when one is already active for this endpoint. Single-stage work and reorientation mode set no goal.
> - Ask user decisions through the native question tool inside the turn. Ending a turn to wait for a prose answer lets the reviewer pause the goal as blocked; when the user's next ordinary reply continues the loop, resume it.
> - Pause the goal before a reorientation explanation and resume it only when the user chooses Continue.
> - Clear the goal when the user stops, changes tasks, or changes the endpoint; set a new one if the new endpoint still spans stages.
>
> Follow the active reference, accept its artifact only when its readiness rules are met, and reroute from evidence. Stop when the requested endpoint is complete, the user stops or changes tasks, progress requires new authority, or remaining work has diminishing returns.
<!-- loop-skill-body:end -->

## Raycast

Import [`skills/loop/assets/raycast-snippets.json`](./skills/loop/assets/raycast-snippets.json) to use `loop ;lp`, `deep grill ;dg`, `deep design ;dd`, `deep build ;db`, and `loop reorient ;wt`. The three `deep-*` snippets ask Loop to read the corresponding bundled reference. Update existing Raycast entries in place after refreshing Loop.

## Update

Re-add `loop` after a release to refresh the skill and all its references:

```bash
npx skills@latest add nxxxsooo/loop -g -y
```

If you installed the old five-skill bundle, remove its four former standalone entries and re-add `loop`. The commands below apply to a global install; omit `-g` from both for a project install.

```bash
npx skills@latest remove deep-grill deep-design deep-build impeccable -g
npx skills@latest add nxxxsooo/loop -g -y
```

Reload the client or start a fresh task when it has cached skill metadata.

## Maintenance and independent releases

The maintained DG source is [`skills/loop/references/deep-grill/`](./skills/loop/references/deep-grill/), including its standalone READMEs, images, and checker. See the [maintenance guide](./docs/standalone-deep-grill.md) for exports and independent releases.

Before releasing, run `python3 scripts/check-leaks.py` to check tracked files for personal context. The [verification checklist](./docs/standalone-deep-grill.md#verify-and-export) explains how to add private patterns locally.

## License

Loop uses the [MIT License](./LICENSE). `deep-grill` carries its own MIT license. The GSAP and shadcn references retain their upstream MIT terms; `impeccable` ships under Apache-2.0 with its upstream `NOTICE.md`. See [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md).
