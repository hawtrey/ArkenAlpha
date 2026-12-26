# ArkenAlpha: 技术细节

[返回主页](README.zh-CN.md)

<a id="how-it-works"></a>

## 工作原理

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#161922", "primaryTextColor": "#eceff6", "primaryBorderColor": "#e0b634", "lineColor": "#8e96aa", "edgeLabelBackground": "#282e40", "tertiaryTextColor": "#eceff6", "noteBkgColor": "#282e40", "noteTextColor": "#eceff6", "noteBorderColor": "#ff9f40", "labelBoxBkgColor": "#282e40", "transitionLabelColor": "#eceff6", "transitionColor": "#8e96aa", "stateLabelColor": "#eceff6", "labelBackgroundColor": "#282e40"}}}%%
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
  `VolScale = sqrt(当前 ATR / 500 根 K 线平均 ATR)`，限制在 1-2：不会小于您设置的参数。追踪止损在最近 28 天较平静的一半时间使用您的参数，在最剧烈时自动放宽至 1.5 倍。止盈**不**缩放。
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

[返回主页](README.zh-CN.md)
