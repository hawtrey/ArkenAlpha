<div align="center">

<a id="top"></a>

<img src="../img/social-preview.png" alt="ArkenAlpha：MetaTrader 5 上的 BTCUSD 自适应网格引擎" width="100%">

<h3>MetaTrader 5 上的 BTCUSD 自适应网格引擎</h3>

<p>一次只管理一个篮子，网格间距随波动率变化，虚拟出场，图表内完整驾驶舱。</p>

[English](../../README.md) &nbsp;|&nbsp; [Español](README.es.md) &nbsp;|&nbsp; [Português](README.pt-BR.md) &nbsp;|&nbsp; [Русский](README.ru.md) &nbsp;|&nbsp; **简体中文**

<br>

[![CI](https://img.shields.io/github/actions/workflow/status/hawtrey/ArkenAlpha/ci.yml?branch=main&style=flat-square&label=CI&logo=githubactions&logoColor=white)](https://github.com/hawtrey/ArkenAlpha/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-3.14-2ea44f?style=flat-square)](../../CHANGELOG.md)
[![Platform](https://img.shields.io/badge/MetaTrader-5-0b5394?style=flat-square)](#get-arkenalpha)
[![Symbol](https://img.shields.io/badge/BTCUSD-M15-f7931a?style=flat-square&logo=bitcoin&logoColor=white)](#get-arkenalpha)
[![Licence](https://img.shields.io/badge/EA-licensed-555?style=flat-square)](../../EULA.md)
[![Tools](https://img.shields.io/badge/tools-MIT-2ea44f?style=flat-square)](../../LICENSE)
[![Telegram](https://img.shields.io/badge/Telegram-@arkenmq5-26a5e4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/arkenmq5)

[![在 Telegram 上获取 ArkenAlpha](https://img.shields.io/badge/%E8%8E%B7%E5%8F%96_ArkenAlpha-@arkenmq5-26a5e4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/arkenmq5)

<table>
<tr>
<td align="center" valign="top" width="25%"><h2>+¥15,830</h2><sub>隔夜利息和佣金前的预估利润，+2,216 欧元，按 12 月 24 日汇率</sub></td>
<td align="center" valign="top" width="25%"><h2>+31.0%</h2><sub>自 2026 年 12 月 19 日起已平仓篮子增长</sub></td>
<td align="center" valign="top" width="25%"><h2>53 / 54</h2><sub>篮子盈利平仓</sub></td>
<td align="center" valign="top" width="25%"><h2>99 欧元</h2><sub>每月，或终身 399 欧元</sub></td>
</tr>
</table>

<sub>模拟账户实时测试，更新于 2026 年 12 月 26 日。 <a href="#forward-test">查看图表</a></sub>

**[网站](https://hawtrey.github.io/ArkenAlpha/)** &nbsp;·&nbsp;
**[实时测试](#forward-test)** &nbsp;·&nbsp;
**[获取 ArkenAlpha](#get-arkenalpha)** &nbsp;·&nbsp;
**[驾驶舱](#the-cockpit)** &nbsp;·&nbsp;
**[购买前须知](#what-to-know-first)** &nbsp;·&nbsp;
**[文档](#documentation)**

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

ArkenAlpha 以真实市场价格交易 BTCUSD。每个已平仓篮子都按账户增长百分比绘制。

<div align="center">
<img src="../img/demo-equity.svg" alt="实时测试，2026 年 12 月 19 日至 26 日：54 个篮子平仓，其中 53 个盈利，+31.0%" width="100%">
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
I accept the ArkenAlpha EULA. I ask for delivery to start now and understand
that I lose my right of withdrawal once the build is delivered. No refunds.
```

终身方案的价格约等于四个月的月度方案。月度版本到期后，EA 不再开新篮子，但会继续管理已开的篮子直到平仓，不会无人看管。
在非授权账户上 EA 不会启动，并在 Experts 日志中说明原因。使用条款：[EULA.md](../../EULA.md)。

> **要求：** MetaTrader 5 build 5000 或更新版本、**对冲**账户、品种 `BTCUSD`（针对 M15 调校）并启用算法交易。
> 默认参数已为 BTCUSD 设置好，无需 `.set` 文件。如需手机提醒，请在*工具 > 选项 > 通知*中填写 MetaQuotes ID。

> [!WARNING]
> **请先使用模拟账户。** 默认网格没有止损。持续的不利行情可能耗尽账户。
> 虚拟出场需要 EA 持续运行并接收报价。[真实 tick 验证尚未完成](DETAILS.zh-CN.md#status-and-validation)。

### 购买前常见问题

<details>
<summary><b>需要什么经纪商和账户？</b></summary>

任何在**对冲**账户上提供 `BTCUSD` 的 MetaTrader 5 经纪商。EA 启动时会检查这两项，不满足则不运行。点差越低越好：默认点差超过 50 点时不入场。

</details>

<details>
<summary><b>需要多少资金？</b></summary>

没有固定下限，取决于经纪商的最小手数。将 `Lot mode` 设为 *Risk based*，驾驶舱会在首笔交易前显示 `Est. loss, L8 + 1 step`，即真实风险敞口。请先用模拟账户。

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

<a id="the-cockpit"></a>

## 驾驶舱

<p align="center">
  <img src="../img/cockpit.png" alt="ArkenAlpha 驾驶舱与 BTCUSD M15 图表" width="100%">
</p>

真实界面，持仓篮子为示例，账户金额已遮盖。[查看无持仓时的面板](../img/cockpit-vertical.png)

<details>
<summary><b>如何阅读面板和图表标记</b></summary>

- **重点在前。** 浮动盈亏、网格层级和第 8 层风险位于顶部。篮子数据只在有持仓时显示。
- **名称不挡视线。** 区域名称会选择遮挡最少的位置，旧区域比当前区域更淡。
- **适配任何屏幕。** 所有绘制都使用逻辑像素，缩放层按终端报告的 DPI 换算。系数每秒检查一次，把图表拖到另一台显示器时驾驶舱会重建。
- **风险一目了然。** 回撤超过 5% 或网格用到三分之一时边框变为**橙色**，超过 10% 或三分之二时变为**红色**。进度条显示回撤和网格深度。
- **图表标记。** 带 HH/HL/LH/LL 标签的主要摆动位、带原因的入场标记、BE / TP / TRAIL 标签、接下来三个网格层级及其手数，以及追踪止损启动的位置。
- **市场区域。** H1 区间及其价值区和成交量分布（tick 成交量）。区间形成时以淡色显示，突破确认后才标为 ACCUMULATION 或 DISTRIBUTION。仅供查看，入场不依赖这些区域。
- **背景参考。** 前一日最高价和最低价、当日开盘价、上下最近的未突破 H4 摆动位、EMA 400 / 800，以及保本价与现价之间的色带。
- **失衡区。** H1、M15 和 M5 上被强势 K 线跳过、此后无人成交的价格。价格进入时缩小，填满后消失。
- **平静、正常或剧烈。** 驾驶舱将当前市场与最近 28 天比较。
- **可选市场数据。** BTC 资金流、大额成交和新闻标题，由 EA 之外的 [`tools/market_feed.py`](../../tools/market_feed.py) 收集。
- **浮动盈亏迷你图**和带累计合计的**最近篮子条**。
- **说明等待原因。** `Waiting for` 显示阻止开新篮子的过滤器；算法交易关闭或终端离线时，状态变为红色。
- **CLOSE ALL 需要点击两次**，避免误触平仓。
- **K 线倒计时**、**美元高影响新闻**框、点击标题折叠（重启后保留）。
- **授权行**显示方案和剩余天数。

</details>

## 功能

| 方面 | 说明 |
|---|---|
| 入场 | 三类信号，一个优先顺序，并参考四小时均线和最新的 H1 失衡区选择方向 |
| 出场 | 虚拟追踪止损，市场比平时更剧烈时自动放宽，最多为 1.5 倍 |
| 配置方案 | Custom、Conservative、Aggressive，以及按余额计算起始手数的**按风险定手数**。驾驶舱显示 `Est. loss, L8 + 1 step` |
| 提醒 | 推送到手机：篮子开仓和平仓、回撤 5% 和 10%、15 分钟后的美元新闻 |
| 校验 | 启动时检查每个参数，消息会写明参数名、允许范围和收到的值 |
| 安全 | 对冲账户和 BTCUSD 检查，点差、时段和横盘过滤，可选的日目标、浮动目标和净值止损 |
| 系统影响 | 无 HTTP 请求和 DLL。EA 写入快照 `gp_status.json` 和交易日志 `gp_journal.sqlite` |

<a id="what-to-know-first"></a>

## 购买前须知

- **默认网格没有止损。** 持续的逆向行情可能耗尽账户。
- **入场信号没有经证实的优势**，在模拟中与随机入场无显著差异。结果和风险由网格决定。
- **从未在策略测试器中用真实 tick 验证过。** 上面的实时测试使用模拟账户，只覆盖几天。

驾驶舱会在首笔交易前显示风险。 [哪些已经测量，哪些没有](DETAILS.zh-CN.md#status-and-validation).

<a id="documentation"></a>

## 文档

| 页面 | 内容 |
|---|---|
| [快速入门（英文）](../getting-started.md) | 安装、首次检查、手数设置与手机提醒 |
| [故障排除（英文）](../troubleshooting.md) | 每条消息的含义和处理方法 |
| [工作原理](DETAILS.zh-CN.md#how-it-works) | 信号、结构、网格与出场 |
| [状态与验证](DETAILS.zh-CN.md#status-and-validation) | 已做的测试及其局限 |
| [参数配置](DETAILS.zh-CN.md#configuration) | 配置方案、按风险定手数以及 EA 管理的持仓 |
| [开源工具](DETAILS.zh-CN.md#open-tools) | 交易报告、Telegram 通知、市场数据等 |
| [路线图](DETAILS.zh-CN.md#roadmap) | 后续工作 |
| [全部参数（英文）](../reference/inputs.md) | 每个参数的默认值和作用 |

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
