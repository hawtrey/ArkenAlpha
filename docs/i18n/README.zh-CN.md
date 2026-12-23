<div align="center">

<a id="top"></a>

<img src="../img/social-preview.png" alt="ArkenAlpha：MetaTrader 5 上的 BTCUSD 自适应网格引擎" width="100%">

<h3>MetaTrader 5 上的 BTCUSD 自适应网格引擎</h3>

<p>一次只管理一个篮子，网格间距随波动率变化，虚拟出场，图表内完整驾驶舱。</p>

[English](../../README.md) &nbsp;|&nbsp; [Español](README.es.md) &nbsp;|&nbsp; [Português](README.pt-BR.md) &nbsp;|&nbsp; [Русский](README.ru.md) &nbsp;|&nbsp; **简体中文**

<br>

[![CI](https://img.shields.io/github/actions/workflow/status/hawtrey/ArkenAlpha/ci.yml?branch=main&style=flat-square&label=CI&logo=githubactions&logoColor=white)](https://github.com/hawtrey/ArkenAlpha/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-3.12-2ea44f?style=flat-square)](../../CHANGELOG.md)
[![Platform](https://img.shields.io/badge/MetaTrader-5-0b5394?style=flat-square)](#get-arkenalpha)
[![Symbol](https://img.shields.io/badge/BTCUSD-M15-f7931a?style=flat-square&logo=bitcoin&logoColor=white)](#get-arkenalpha)
[![Licence](https://img.shields.io/badge/EA-licensed-555?style=flat-square)](../../EULA.md)
[![Tools](https://img.shields.io/badge/tools-MIT-2ea44f?style=flat-square)](../../LICENSE)
[![Telegram](https://img.shields.io/badge/Telegram-@arkenmq5-26a5e4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/arkenmq5)

[![在 Telegram 上获取 ArkenAlpha](https://img.shields.io/badge/%E8%8E%B7%E5%8F%96_ArkenAlpha-@arkenmq5-26a5e4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/arkenmq5)

<table>
<tr>
<td align="center" width="25%"><h2>+1,312 欧元</h2><sub>已平仓净利润</sub></td>
<td align="center" width="25%"><h2>+18.3%</h2><sub>自 2026 年 12 月 19 日起账户增长</sub></td>
<td align="center" width="25%"><h2>29 / 29</h2><sub>篮子盈利平仓</sub></td>
<td align="center" width="25%"><h2>99 欧元</h2><sub>每月，或终身 399 欧元</sub></td>
</tr>
</table>

<sub>模拟账户实时测试，更新于 2026 年 12 月 23 日。 <a href="#forward-test">查看图表</a></sub>

**[实时测试](#forward-test)** &nbsp;·&nbsp;
**[获取 ArkenAlpha](#get-arkenalpha)** &nbsp;·&nbsp;
**[工作原理](#how-it-works)** &nbsp;·&nbsp;
**[模拟结果](#simulation-results)** &nbsp;·&nbsp;
**[参数配置](#configuration)** &nbsp;·&nbsp;
**[工具](#open-tools)** &nbsp;·&nbsp;
**[路线图](#roadmap)**

</div>

<br>

| 品种 | 账户 | 终端 | 系统影响 |
|:---:|:---:|:---:|:---:|
| BTCUSD，针对 M15 调校 | 对冲账户，先用模拟盘 | MetaTrader 5 build 5000+ | 无 DLL，无 HTTP 请求 |

> [!NOTE]
> 本译文可能落后于作为基准的[英文 README](../../README.md)。

**ArkenAlpha** 是一款原生 MQL5 智能交易程序（EA），用于对冲账户上的 BTCUSD。它一次只管理一个篮子，随波动率调整
入场间距，并在 MetaTrader 5 内跟踪出场。

本仓库是项目的公开主页：文档、在 EA 旁运行的开源工具、issue 与讨论区。EA 本身以授权版本分发，
见[获取 ArkenAlpha](#get-arkenalpha)。

<a id="forward-test"></a>

## 实时测试

当前版本以真实市场价格交易 BTCUSD。每个已平仓篮子都按账户增长百分比绘制。

<div align="center">
<img src="../img/demo-equity.svg" alt="实时测试，2026 年 12 月 19 日至 23 日：29 个篮子平仓，全部盈利，增长 18.3%" width="100%">
</div>

<sub>模拟账户，净值为扣除隔夜利息和佣金前的估算。过往业绩不保证未来结果。</sub>

<a id="get-arkenalpha"></a>

## 获取 ArkenAlpha

每个版本都为其所有者单独编译：只在指定的交易账户上运行，不需要联网、激活服务器或 DLL。

| 方案 | 价格 | 包含内容 |
|---|:---:|---|
| **月度** | **99 欧元** / 月 | 为您的账户编译、运行至到期日的版本，含期间发布的所有更新。续费即可继续使用。 |
| **终身** | **399 欧元** 一次性 | 为您的账户编译、没有到期日的版本，含以后所有更新。 |

1. 在 Telegram 上联系 [@arkenmq5](https://t.me/arkenmq5)，说明方案和您的 MetaTrader 5 账号（每个许可证一个账户），并附上 [EULA](../../EULA.md) 中的接受声明。不退款。
2. 通过 Wise 付款（银行卡、转账或 Wise 余额，全球可用）后，您会收到为该账户编译的 `ArkenAlpha.ex5`。
3. 将其复制到终端的 `MQL5/Experts/` 文件夹，把 **ArkenAlpha** 加载到 BTCUSD 图表并允许算法交易。

首条消息示例：

```text
您好，我想购买 ArkenAlpha 月度方案。
账号：12345678
经纪商：<您的经纪商>
I accept the ArkenAlpha EULA. I ask for delivery to start now and understand that I lose my right of withdrawal once the build is delivered. No refunds.
```

终身方案的价格约等于四个月的月度方案。月度版本到期后，EA 不再开新篮子，但会继续管理已开的篮子直到平仓，不会无人看管。
在非授权账户上 EA 不会启动，并在 Experts 日志中说明原因。使用条款：[EULA.md](../../EULA.md)。

> **要求：** MetaTrader 5 build 5000 或更新版本、**对冲**账户、品种 `BTCUSD`（针对 M15 调校）并启用算法交易。
> 默认参数已为 BTCUSD 设置好，无需 `.set` 文件。如需手机提醒，请在*工具 > 选项 > 通知*中填写 MetaQuotes ID。

> [!WARNING]
> **请先使用模拟账户。** 默认网格没有止损。持续的不利行情可能耗尽账户。
> 虚拟出场需要 EA 持续运行并接收报价。[真实 tick 验证尚未完成](#status-and-validation)。

### 购买前常见问题

<details>
<summary><b>需要什么经纪商和账户？</b></summary>

任何在**对冲**账户上提供 `BTCUSD` 的 MetaTrader 5 经纪商。EA 启动时会检查这两项，不满足则不运行。点差越低越好：默认点差超过 50 点时不入场。

</details>

<details>
<summary><b>需要多少资金？</b></summary>

没有固定下限，取决于经纪商的最小手数。将 `Lot mode` 设为 *Risk based*，驾驶舱会在首笔交易前显示 `Risk at L8`，即真实风险敞口。请先用模拟账户。

</details>

<details>
<summary><b>需要 VPS 吗？</b></summary>

实盘交易需要。出场是虚拟的，终端必须保持运行和连接。靠近经纪商服务器的 VPS 或 MetaTrader 内置虚拟主机都可以。

</details>

<details>
<summary><b>需要联网或激活服务器吗？</b></summary>

不需要。许可证已编译进您的版本。EA 不发出任何网络请求，也不加载 DLL。

</details>

<details>
<summary><b>月度许可证到期后会怎样？</b></summary>

EA 不再开新篮子，已开的篮子会继续管理直到平仓。驾驶舱显示到期日，最后七天变为琥珀色。续费即可收到新版本。

</details>

<details>
<summary><b>可以更换账户或经纪商吗？</b></summary>

可以。把新账号发给 [@arkenmq5](https://t.me/arkenmq5)，您会收到为该账户编译的版本。一个版本绝不会在两个账户上运行。

</details>

<details>
<summary><b>可以分享或转售我的副本吗？</b></summary>

不可以。每个版本锁定一个账户，[EULA](../../EULA.md) 禁止复制、分享和转售。

</details>

<details>
<summary><b>更新如何获取？</b></summary>

每个新版本都会通过 Telegram 私下发送给您，并为您的账户编译。月度方案包含付费期内发布的更新，终身方案包含以后所有更新。参见 [changelog](../../CHANGELOG.md)。

</details>

<details>
<summary><b>可以退款吗？</b></summary>

不可以。每个版本都为您的账户编译并立即交付，因此所有销售均为最终交易。付款前您需发送 [EULA](../../EULA.md) 中的接受声明，其中包含此条款。请先在模拟账户和策略测试器中试用。

</details>

<details>
<summary><b>可以先回测吗？</b></summary>

可以。策略测试器始终允许使用，任何账户均可，没有到期日。

</details>

## 驾驶舱

<p align="center">
  <img src="../img/cockpit.png" alt="ArkenAlpha 驾驶舱与 BTCUSD M15 图表" width="100%">
</p>

[查看竖版视图](../img/cockpit-vertical.png) · 模拟账户金额已遮盖。

<details>
<summary><b>如何阅读面板和图表标记</b></summary>

- **适配任何屏幕。** 所有绘制都使用逻辑像素，缩放层按终端报告的 DPI 换算。系数每秒检查一次，把图表拖到另一台显示器时驾驶舱会重建。
- **风险一目了然。** 回撤超过 5% 或网格用到三分之一时边框变为**橙色**，超过 10% 或三分之二时变为**红色**。进度条显示回撤和网格深度。
- **图表标记。** 带 HH/HL/LH/LL 标签的主要摆动位、带原因的入场标记、BE / TP / TRAIL 标签、接下来三个网格层级及其手数，以及追踪止损启动的位置。
- **市场区域。** H1 区间及其价值区和成交量分布（tick 成交量）。区间形成时以淡色显示，突破确认后才标为 ACCUMULATION 或 DISTRIBUTION。仅供查看，入场不依赖这些区域。
- **背景参考。** 前一日最高价和最低价、当日开盘价、EMA 400 / 800，以及保本价与现价之间的色带。
- **可选市场数据。** BTC 资金流、大额成交和新闻标题，由 EA 之外的 [`tools/market_feed.py`](../../tools/market_feed.py) 收集。
- **浮动盈亏迷你图**和带累计合计的**最近篮子条**。
- **K 线倒计时**、**美元高影响新闻**框、点击标题折叠（重启后保留）。
- **授权行**显示方案和剩余天数。

</details>

## 功能

| 方面 | 说明 |
|---|---|
| 入场 | 三类信号，一个优先顺序 |
| 配置方案 | Custom、Conservative、Aggressive，以及按余额计算起始手数的**按风险定手数**。驾驶舱显示 `Risk at L8` |
| 提醒 | 推送到手机：篮子开仓和平仓、回撤 5% 和 10%、15 分钟后的美元新闻 |
| 校验 | 启动时检查每个参数，消息会写明参数名、允许范围和收到的值 |
| 安全 | 对冲账户和 BTCUSD 检查，点差、时段和横盘过滤，可选的日目标、浮动目标和净值止损 |
| 系统影响 | 无 HTTP 请求和 DLL。EA 写入快照 `gp_status.json` 和交易日志 `gp_journal.sqlite` |

<a id="how-it-works"></a>

## 工作原理

```mermaid
flowchart LR
    T([报价]) --> S[扫描持仓]
    S --> B{篮子已开?}
    B -- 否 --> F[过滤：时段、点差、横盘]
    F --> G[信号：流动性扫荡、反转K线、回调]
    G --> O[开第一单]
    B -- 是 --> X{出场检查}
    X -- 触发 --> C[平掉篮子]
    X -- 持有 --> L{到达网格间距且过滤通过?}
    C --> W([等待])
    L -- 是 --> A[加一层：手数 x 倍数]
    L -- 否 --> W
    O --> W
    A --> W
```

<details>
<summary><b>信号、结构与网格详情</b></summary>

- **信号（按优先级）：** 流动性扫荡；结构性底部或顶部的反转 K 线（pin bar、吞没、动能反转、成交量高潮）；趋势内回调。
- **结构：** 基于最近 400 根已收盘 K 线的 ATR 之字形（1.5 ATR），给出趋势、波段、回撤、底部和顶部。每个阈值都是 ATR 或平均波幅的倍数。
- **网格：** 第 `n` 层使用 `手数 x 倍数^n`，按经纪商手数步长向下取整。间距为 `步长 x VolScale`，其中
  `VolScale = sqrt(当前 ATR / 500 根 K 线平均 ATR)`，限制在 0.5-2。止盈和追踪止损**不**缩放。
- **出场：** 篮子按手数加权的单一保本价、虚拟止盈和追踪止损，先平最大手数。
- **恢复：** 终端重启后重建篮子；若 magic 号改变，会根据 EA 注释**接管**自己的订单。

</details>

<a id="simulation-results"></a>

## 模拟结果

四年模拟中始终有效的只有一个杠杆：**让网格间距跟随波动率**。

<div align="center">
<img src="../img/adaptive-step.png" alt="最大回撤：固定间距与自适应间距，2023 至 2026" width="80%">
</div>

相反，入场信号**相对随机入场没有统计显著的优势**（915,000 组参数通过稳健性测试的频率与随机对照大致相同）。
风险由网格决定，因此项目把精力放在网格、驾驶舱和风险控制上，而不是更多信号。

<a id="configuration"></a>

## 参数配置

| 方案 | 间距 | 倍数 | 最大订单数 |
|---|---|---|---|
| Custom | 自定义 | 自定义 | 自定义 |
| Conservative | 900 点 | 1.10 | 31 |
| Aggressive | 400 点 | 1.27 | 31 |

`Lot mode = Risk based` 会选择最大的起始手数，使篮子到达第 8 层且价格再逆向一步时的亏损不超过余额的 `Risk percent`。
手数不会低于经纪商的最小手数。

每个参数的默认值和作用（英文）：[docs/reference/inputs.md](../reference/inputs.md)。

## 持仓范围

- 在图表品种上，EA 跟踪使用其 magic 号、magic 0（包括手动持仓）以及注释与 EA 联系方式一致的其他 magic 号的持仓。其他品种不受影响。
- 篮子的自动出场可能会同时平掉**手动持仓**。
- **CLOSE ALL TRADES** 会尝试平掉本品种上所有被跟踪的持仓，并取消 EA magic 号或 magic 0 的挂单。点击后请在终端中检查。

<a id="status-and-validation"></a>

## 状态与验证

- 编译结果 **0 错误 0 警告**，每个模块也能单独编译。
- **尚未在 MetaTrader 5 策略测试器中用真实 tick 验证。**
- 模拟使用 208 万根 M1 K 线（2023-2026），未计入隔夜利息和佣金，使用 K 线而非 tick。

<a id="open-tools"></a>

## 开源工具

这里的一切都采用 MIT 许可，在 EA **之外**运行，读取其日志或本地文件，从不改变交易行为。

| 工具 | 作用 |
|---|---|
| [`tools/journal.py`](../../tools/journal.py) | 从 EA 交易日志或 Experts 日志生成交易报告 |
| [`tools/notifier.py`](../../tools/notifier.py) | Telegram 通知：篮子开仓和平仓、警告。EA 本身仍不联网 |
| [`tools/market_feed.py`](../../tools/market_feed.py) | 来自公开来源的 BTC 资金流、大额成交和新闻标题。写入一个供 EA 读取的本地文件，仅供显示 |
| [`tools/reconcile.py`](../../tools/reconcile.py) | 将成交导出中每个持仓的结算结果与交易日志对比，只读 |
| [`tools/mtlog.py`](../../tools/mtlog.py) | 交易日志和通知共用的 Experts 日志读取器 |

欢迎为工具和文档贡献代码：请阅读 [CONTRIBUTING.md](../../CONTRIBUTING.md) 和[架构决策](../adr/README.md)。

## 安全

EA 不导入 DLL，也不联网，授权检查同样离线完成。它的本地文件和 Experts 日志包含账户状态：请保存在本地，分享前遮盖金额。
见 [SECURITY.md](../../SECURITY.md)。

<a id="roadmap"></a>

## 路线图

| 优先级 | 工作 |
|---|---|
| 1 | 用一个已平仓的模拟篮子核对 SQLite 交易日志与 Experts 日志 |
| 2 | 在隔离的模拟终端上用真实 tick 建立策略测试器基准 |
| 3 | 在同一时段检查模拟器的准确度 |
| 4 | 测试保证金控制：保证金不足、点差跳升、平仓中断和重启 |
| 5 | 冻结参数后在未见过的时段评估稳健性，包括亏损时段 |

## 社区

[讨论区](https://github.com/hawtrey/ArkenAlpha/discussions) · [支持](../../SUPPORT.md) ·
[行为准则](../../CODE_OF_CONDUCT.md) · [贡献指南](../../CONTRIBUTING.md) · Telegram [@arkenmq5](https://t.me/arkenmq5)

## 许可

本仓库中的工具、测试和文档采用 [MIT 许可](../../LICENSE)。
ArkenAlpha EA 为专有软件，按 [EULA](../../EULA.md) 向每位客户单独授权。

<div align="center">

<sub>杠杆产品交易具有较高的亏损风险。模拟结果不代表未来表现。</sub>

<br>

**[返回顶部](#top)**

</div>
