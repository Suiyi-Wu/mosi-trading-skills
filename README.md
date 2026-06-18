# 📊 墨斯交易技能包 (Mòsī Trading Skills)

一套完整的中文金融交易技能包，适用于 [Hermes Agent](https://hermes-agent.nousresearch.com)。

## 📦 包含的技能

| # | 技能 | 说明 | 大小 |
|---|------|------|------|
| 1️⃣ | **stock-analysis** | 股票分析 — 基本面（财务/估值/DCF）+ 技术面（K线/指标）+ Python 实现 | 16K |
| 2️⃣ | **trading-skills** | 操盘技能 — 订单类型、仓位管理（凯利公式）、风险控制、交易心理学 | 13K |
| 3️⃣ | **quant-analysis** | 量化分析 — 回测框架（Backtrader/VNPY/Qlib）、因子模型、ML策略 | 19K |
| 4️⃣ | **daban-techniques** | 打板技巧 — 首板/二板/龙头战法、盘口语言、情绪周期、龙虎榜解读 | 20K |

## 🚀 安装方式

```bash
# 在 Hermes Agent 中安装
hermes skills install Suiyi-Wu/mosi-trading-skills/skills/finance/stock-analysis
hermes skills install Suiyi-Wu/mosi-trading-skills/skills/finance/trading-skills
hermes skills install Suiyi-Wu/mosi-trading-skills/skills/finance/quant-analysis
hermes skills install Suiyi-Wu/mosi-trading-skills/skills/finance/daban-techniques
```

或在会话中加载：
```
/skill stock-analysis
/skill trading-skills
/skill quant-analysis
/skill daban-techniques
```

## 📖 技能详情

### 1. Stock Analysis (股票分析)
- 基本面分析：财务报表解读、杜邦分析、估值指标（PE/PB/PS/DCF/ROE）
- 技术面分析：K线形态、均线、MACD、KDJ、RSI、布林带
- 数据源：yfinance（美股）、AkShare（A股）
- 完整代码示例：DCF模型、技术指标计算、K线图绘制

### 2. Trading Skills (操盘技能)
- 订单类型：市价/限价/止损/OCO/条件单
- 仓位管理：凯利公式、固定比例法、金字塔加仓
- 风险控制：ATR止损、最大回撤、风险平价
- 交易心理学：7大认知偏差、纪律训练
- A股交易规则详解

### 3. Quant Analysis (量化分析)
- 框架对比：Backtrader / Zipline / VNPY / Qlib
- 策略类型：趋势跟踪、均值回归、配对交易
- 回测方法论：Walk-Forward、过拟合防范、蒙特卡洛
- 因子模型：Fama-French 多因子、A股因子库
- 机器学习：XGBoost、LSTM 在量化中的应用

### 4. Da Ban Techniques (打板技巧)
- 涨停板制度详解与时间窗口
- 经典战法：首板/二板定龙头/龙头战法/弱转强
- 盘口语言：封单量、撤单、排板、扫板
- 涨停类型：加速板、换手板、一字板、T字板
- 短线情绪周期五阶段模型
- 龙虎榜解读 + 知名游资席位分析

## ⚠️ 免责声明

本技能包仅供学习和研究使用，**不构成任何投资建议**。股市有风险，投资需谨慎。量化交易和打板策略涉及高风险，请在充分了解相关风险后再进行操作。

## 📜 许可证

MIT License

---

*Created by 墨斯 (Mòsī) · 2026*
