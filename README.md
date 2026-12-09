<p align="right"><a href="./README.en.md">English</a></p>

<p align="center">
  <img src="./assets/grill-loop-cover.jpg" alt="一根海泡绿绳索穿过四个石墨黑几何体，把它们串成一条持续运转的回路" width="100%">
</p>

<h1 align="center">loop</h1>

<p align="center"><strong>一次触发，三个深循环，交付可验证结果。</strong></p>

<p align="center">
  <a href="#安装"><img src="https://img.shields.io/badge/安装-skills.sh-111820?style=flat-square" alt="通过 skills.sh 安装"></a>
  <a href="https://github.com/nxxxsooo/loop/releases"><img src="https://img.shields.io/github/v/release/nxxxsooo/loop?style=flat-square&color=5eead4" alt="最新版本"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/许可证-MIT-5eead4?style=flat-square" alt="MIT 许可证"></a>
</p>

`loop` 是持久的产品工作编排器：一次触发后，普通回复持续当前子循环，按产物就绪状态从想法推进到已验证结果。`loop` 隐式承接完整生命周期，不必显式点名；它的重定向模式负责跨工作流的解释与续接控制，不创建第二份持久计划。

在 OpenCode 中，loop 构建会把请求的终点注册为内置 `/goal`。OpenCode 的 reviewer 持续推进会话，直到可见证据表明终点已达成。重定向解释会暂停目标；停止或切换任务会清除目标。

```text
想法 -> deep-grill -> Product Brief
     -> deep-design -> Build Contract
     -> deep-build -> 已验证结果
```

## 安装

本仓库只安装一个 Skill：`loop`。所有内置模式和参考资料随它一起安装：

```bash
npx skills@latest add nxxxsooo/loop
```

需要直接完成全局安装时：

```bash
npx skills@latest add nxxxsooo/loop -g -y
```

[deep-grill 独立仓库](https://github.com/nxxxsooo/deep-grill) 从同一份源码单独发布想法澄清与方案审查：

```bash
npx skills@latest add nxxxsooo/deep-grill --skill deep-grill -g -y
```

要启动完整流程，可以直接要求推进设计和实现，也可以明确调用 `$loop`：

> 使用 $loop 把这个想法推进到设计和实现。

后续普通回复会继续当前模式。只做一个阶段时，直接说「帮我审查这个方案」或「按已确认的 Build Contract 实现」。Loop 会完成该阶段，不启动完整流程，也不设置客户端原生目标。

## Loop 与内置模式

[Loop](./skills/loop/SKILL.md) 负责推进产品工作和重定向解释，按需读取以下参考资料：

- [Deep Grill](./skills/loop/references/deep-grill/deep-grill.md) 澄清想法、压力测试方案，直到 Product Brief 或审查结论确认。
- [Deep Design](./skills/loop/references/deep-design/deep-design.md) 将产品意图写成经确认的 Build Contract。[参考索引](./skills/loop/references/deep-design/deep-design.md#on-demand-component-and-motion-guidance)收录 `greensock/gsap-skills` 的 8 个官方主题，以及 React Bits 和 shadcn 指南。
- [Deep Build](./skills/loop/references/deep-build/deep-build.md) 实现并验证已确认的 Build Contract。
- [Impeccable](./skills/loop/references/impeccable/impeccable.md) 原样打包自 `pbakaus/impeccable`，提供界面设计、审查、动效与打磨方法。

[`bundle-sources.json`](./bundle-sources.json) 记录 Impeccable、GSAP 参考文件及许可证的上游提交和文件哈希，由 `scripts/check-bundle.py` 校验。

## `?` 与 `$what`：解释后再续接

在任一活跃工作流中，整条消息只有：

```text
?
```

或显式调用 `$what`（OpenCode 中为 `@what`），都会进入 loop 的重定向模式，暂停当前动作。它会说明最后确认点、当前工作流和步骤、已变化的产物、这些状态的重要性，以及原本准备执行的下一步。普通句子里包含 `?` 不会触发；没有可续接任务时，会询问要围绕哪个任务解释。

在 [OpenCode Annotate](https://github.com/nxxxsooo/opencode-annotate) 中选中一段文字并按 **what?** 即可标记。附加的重定向指令会进入 loop 的同一模式：先用平实语言逐段解释标记内容，必要时举例，再决定是否继续原来的下一步。

解释活跃工作后，loop 必须等待你选择「继续（推荐）」「调整下一步」或「停止」；只有选择继续，才会执行原本的下一步。客户端原生提问工具当前可调用时使用本地化原生界面；不可调用时立即在当前模式用同语言的简洁文字给出相同选择。不会为了提问或续接要求切换到 Plan mode。

## 原生问题工具

`deep-grill` 和 `deep-design` 用当前客户端的原生问题工具处理归用户所有的实质决定；当前模式没有问题工具，或你选择文字时，直接用同语言的简洁文字问题继续，不要求切换模式。待决分支和推荐项保持不变，普通回复即可继续同一决策树。

## 规格与设计

`deep-design` 负责完整的规格和设计过程。TDD、调试、评审和验证等专项方法可以支撑某个构建切片，但不应额外创建持久计划。相关 OpenSpec change 已经活跃时，它的 artifacts 是唯一的实体 Build Contract 和任务状态；仅初始化了 OpenSpec 不会触发新 change。只有用户明确要求，或工作属于耐久、多会话、跨组件、迁移、安全、重要架构或需要长期交接的范围，才创建或使用新的 OpenSpec change。

领域、架构、前端、测试和交付等专家能力由当前子循环按需调用，用户无需管理内部路由。

`deep-design` 统筹设计流程并产出 Build Contract；`impeccable` 负责界面设计、审查与打磨，其结果回到同一份契约。`design-taste-frontend` 已停用，不再作为默认专家、依赖或 bundle 内容。

### UI 设计与重构

`deep-design` 同时承接新 UI、局部重构和完整重构：确认范围与保留行为，选择产品／UI／两者／不做外部研究，提供有真实图片和逐项反馈的参考板，视觉选择可在环境允许时走本地浏览器实时评审，收敛视觉与交互方向，再决定是否先做高保真预览。已确认的选择直接复用，后端任务跳过这些 UI 步骤。

如已安装 `ui-research`，可按需用于参考研究。查找免费动效时阅读内置 React Bits 指南，使用 shadcn/ui 时阅读 shadcn 指南，Build Contract 选定 GSAP 时阅读相关主题。研究数量、付费页面和特定客户端模式都不是额外门槛。旧 `rebuild-ui-design` 的流程已融入；界面设计与改进由 `impeccable` 提供方法，生产实现由 `deep-build` 负责。

所有决定进入同一份 Build Contract。`deep-build` 负责实际页面、浏览器交互和截图验证；大范围重构先验收一个代表性完整流程，再迁移剩余页面。预览修订不会被当作批准，也不会因为研究了某个组件就自动安装它。

参考方法见 [UI 工作流](skills/loop/references/deep-design/references/ui-design-workflow.md)和[视觉证据](skills/loop/references/deep-design/references/visual-evidence.md)。

## 完整 loop 契约

以下内容与 [`skills/loop/SKILL.md`](./skills/loop/SKILL.md) 保持完全一致：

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

导入 [`skills/loop/assets/raycast-snippets.json`](./skills/loop/assets/raycast-snippets.json)，即可使用 `loop ;lp`、`deep grill ;dg`、`deep design ;dd`、`deep build ;db` 和 `loop reorient ;wt`。三条 `deep-*` 快捷指令让 Loop 读取对应的内置参考。刷新 Loop 后，请原位更新已有的 Raycast 条目。

## 更新

发布后重新添加 `loop`，即可刷新 Skill 和全部参考资料：

```bash
npx skills@latest add nxxxsooo/loop -g -y
```

如果安装过旧版的五个 Skill，请移除其中四个独立条目，再重新添加 `loop`。下面是全局安装的迁移命令；如果装在项目里，两条命令均去掉 `-g`。

```bash
npx skills@latest remove deep-grill deep-design deep-build impeccable -g
npx skills@latest add nxxxsooo/loop -g -y
```

如果客户端已经缓存 Skill 元数据，请重新加载或新建任务。

## 维护与独立发布

DG 的维护源码位于 [`skills/loop/references/deep-grill/`](./skills/loop/references/deep-grill/)，包含独立版 README、图片和校验脚本。导出和单独发布流程见[维护说明](./docs/standalone-deep-grill.md)。

发布前运行 `python3 scripts/check-leaks.py`，检查 Git 跟踪的文件中是否含有个人信息。[验证清单](./docs/standalone-deep-grill.md#verify-and-export)说明了如何在本地添加私有匹配规则。

## 许可证

Loop 使用 [MIT License](./LICENSE)，`deep-grill` 附有自己的 MIT 许可证。GSAP 和 shadcn 参考资料保留上游 MIT 条款；`impeccable` 按 Apache-2.0 分发，并附上游 `NOTICE.md`。详见 [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md)。
