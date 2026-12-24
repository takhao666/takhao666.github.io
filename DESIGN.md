---
version: alpha
name: TAK.
description: 个人站点导航，双风格（CYBER 赛博朋克 / MELANCHOLY 忧郁），每次访问先过风格选择页。规范写死于此，改站先读它，风格不许跑偏。

colors:
  cyber:
    bg: "#04050b"
    fg: "#e6f0ff"
    soft: "#9aa9cc"
    muted: "#7d8bb0"
    line: "rgba(0,240,255,.22)"
    card: "rgba(7,11,26,.84)"
    top: "rgba(4,5,11,.74)"
    accent-a: "#00f0ff"
    accent-b: "#ff2bd6"
    cat-0-account: "#00f0ff"
    cat-1-voice: "#b46bff"
    cat-2-resource: "#39ff88"
    cat-3-forum: "#ffb020"
  melancholy:
    bg: "#0a0d12"
    fg: "#c3cad6"
    soft: "#8f9aab"
    muted: "#778394"
    line: "rgba(165,180,205,.13)"
    card: "rgba(18,23,31,.68)"
    top: "rgba(10,13,18,.6)"
    accent-a: "#8fa6c4"
    accent-b: "#b09aa8"
    cat-0-account: "#8fa6c4"
    cat-1-voice: "#a79bb8"
    cat-2-resource: "#8aa79f"
    cat-3-forum: "#b8a58c"

typography:
  head-cyber:
    fontFamily: '"Rajdhani","DIN Alternate","Bahnschrift","PingFang SC","Microsoft YaHei",sans-serif'
  head-melancholy:
    fontFamily: '"Noto Serif SC","Source Han Serif SC","Songti SC","STSong","SimSun",serif'
  body:
    fontFamily: '"PingFang SC","HarmonyOS Sans SC","Microsoft YaHei",system-ui,sans-serif'
    lineHeight: 1.6
  mono:
    fontFamily: 'ui-monospace,"SF Mono","JetBrains Mono",Menlo,Consolas,monospace'
  body-sizes: "正文只用 3 档：标题 / 正文 14-15px / 小字 12.5-13px；数字一律 tabular-nums；最小字号 12px"

rounded:
  cyber: 0px
  melancholy: 16px
  melancholy-pill: 999px

motion:
  reveal:
    duration: 700ms
    timingFunction: "cubic-bezier(.2,.8,.2,1)"
  reveal-melancholy:
    duration: 1400ms
    timingFunction: "cubic-bezier(.2,.8,.2,1)"
  hover:
    duration: 300ms
    timingFunction: "ease-out"
  gate-exit-cyber:
    duration: 580ms
  gate-exit-melancholy:
    duration: 920ms
---

# TAK. 设计规范

本站是个人站点导航（目录型工具页）：打开直接进内容，不做营销式大横幅。
双风格是身份，不许合并、不许简化、不许「优化」掉：

- **CYBER**：霓虹青 #00f0ff + 品红 #ff2bd6，WebGL 域扭曲噪声 + 透视霓虹网格，故障字，扫描线，直角（圆角 0）。
- **MELANCHOLY**：蓝灰衬线，canvas 雨 + 雾 + 月晕 + 涟漪 + 尘，圆角 16px、胶囊按钮。
- 背景另有 10 组电影胶片动态渐变层（波光粼粼，自动循环，深底浓色；选择页不透底，配色牌在左下角），2026-12-24 定版，不许删。
- 每次访问先过风格选择页（`GATE_EVERY_VISIT = true`，localStorage 键 `tak-theme`，
  `?theme=cyber|melancholy` 可跳过，顶栏「◐ 风格」重开选择页）。

## 选择页文案（逐字，不许改）

- 忧郁卡：「我们始终行走在时间的长河里，以为自己在寻找世界，殊不知，我们真正寻找的，是自己。」
- 赛博卡：「不困于昨日，不惑于人言，不止于眼前。以独立之精神，观万物之变化；以清醒之灵魂，走自己的路。」
- 站名只有一个主标题「TAK.」，不许拼「账号购买·声音克隆·资源」式组合标题。

## 结构与内容规则

- 分类顺序固定：**账号购买 / 声音克隆 / 资源 / 线报论坛**。分类格子（tiles）是唯一筛选器，
  不许再加第二套筛选 UI（chips 条已删，别加回来）。
- 声音克隆只放 OmniVoice 免费版一个。
- 卡片只留：站名、域名、一句描述、价格（有才写）、打开按钮。线报论坛另带活跃度证据标签。
- **每条描述正好 30 个字**（含标点，Python `len()` 验），多一个少一个都不行。
- 站主给的站按内容起名加备注、直接收录可打开，不打「未核实」徽章；页面必须有搜索。
- DATA 行格式：`[分类序号, 分组名, 站名, 域名或路径, 描述, 价格, 标签]`，域名不带 `https://`
  （查询串如 `?from=8004`、路径如 `linux.do/latest` 直接写在域名位）。
- 改内容必须 DATA 与预渲染静态 HTML 同步改（无 JS 也要完整可见），计数四处同步：
  分类格子、分区标题、hero 统计、INDEX 行。JS 渲染会按 DATA 重算，但静态值不许留旧数。
- DATA 行之间必须有逗号（漏逗号整页黑屏，`node --check` 查不出来，改完必须真跑一遍渲染）。

## 可用性底线（2026-12-24 按谷歌设计技能/a11y 规范定）

- 文字对比度 WCAG AA ≥ 4.5:1（两主题 muted 都已达标：赛博 6.0、忧郁 5.06，不许调暗回去）。
- 键盘焦点必须可见：格子、卡片、风格按钮、搜索框都有 `:focus-visible` 描边（--a 色 2px）。
- 点击热区 ≥ 44px（风格按钮、选择页关闭钮已达标；整张卡片是链接）。
- 分类格子带 `aria-pressed`，筛选/搜索结果数走 `aria-live` 播报，搜索框带 `aria-label`。
- 性能底线：卡片/格子禁用 `backdrop-filter` 毛玻璃（33 张卡压在动画背景上拖动必卡，2026-12-24 实测），
  玻璃感靠卡片底色不透明度补偿；分类横条不许加 scroll-snap（吸附跟手打架，拖移发涩）。
- 动效尊重 `prefers-reduced-motion`：关动画、内容直接显示；背景特效只画一帧静态。
- 过渡写明属性，禁止 `transition: all`；悬停 300ms ease-out，入场赛博 700ms / 忧郁 1400ms。
- 渐进增强：无 JS 时选择页隐藏、内容全显；入场动画有 2 秒强制显示安全网，永不黑屏。

## 改站流程

1. 先读本文件，再改 `tak-dual-theme.html`（工作文件），改完复制为 `index.html`。
2. 自检：DATA 行数、描述全 30 字、脚本语法、链接清单与改前 diff、计数四处一致。
3. 推到域名前必须站主点头；Pages 构建卡住时用 API 重新触发构建，不空推代码。
