---
name: stock-analysis
description: "Guide and tools for stock market analysis: fundamental analysis (financial statements, valuation ratios, DCF models), technical analysis (candlestick patterns, indicators MA/MACD/KDJ/RSI/BOLL), and Python implementations using yfinance, pandas, ta-lib, mplfinance, akshare."
version: 1.0.0
author: 墨斯 (Mòsī)
license: MIT
metadata:
  hermes:
    tags: [stock, finance, technical-analysis, fundamental-analysis, python, investing, a-share]
    related_skills: [trading-skills, quant-analysis, daban-techniques]
---

# 股票分析 (Stock Analysis) 知识体系

## Overview

综合性的股票分析知识库，涵盖基本面分析、技术面分析两大支柱，以及完整的 Python 实现代码。适用于个人投资者研究个股、构建分析框架、自动化数据获取和可视化。

## When to Use

- 用户需要分析某只股票的基本面或技术面
- 用户询问估值指标（PE/PB/PS/DCF/ROE）的含义和计算方法
- 用户需要获取股票数据并生成图表
- 用户询问技术指标（MACD/KDJ/RSI/布林带）的信号含义
- 用户需要 A 股/港股/美股的 Python 数据获取代码

---

## 1. 基本面分析 (Fundamental Analysis)

### 1.1 三大财务报表

| 报表 | 用途 | 核心关注点 |
|------|------|-----------|
| 利润表 (IS) | 盈利能力 | 营收、毛利率、净利率、EPS |
| 资产负债表 (BS) | 财务健康 | 资产负债率、流动比率、速动比率 |
| 现金流量表 (CF) | 现金质量 | 经营性现金流、自由现金流 |

### 1.2 估值指标速查表

| 指标 | 全称 | 公式 | 适用场景 | 参考区间 |
|------|------|------|---------|---------|
| PE | 市盈率 | 股价/每股收益 | 盈利稳定的公司 | 15-25 倍合理 |
| PB | 市净率 | 股价/每股净资产 | 银行、地产等重资产 | 1-3 倍 |
| PS | 市销率 | 市值/营收 | 尚未盈利的成长股 | 视行业而定 |
| PCF | 市现率 | 市值/经营现金流 | 现金流稳定的公司 | 10-20 倍 |
| DCF | 现金流折现 | 未来FCF折现 | 现金流可预测的公司 | 计算结果 |
| ROE | 净资产收益率 | 净利润/净资产 | 衡量盈利质量 | >15%优秀 |
| ROA | 总资产收益率 | 净利润/总资产 | 衡量资产效率 | >5%良好 |
| 股息率 | Dividend Yield | 每股股息/股价 | 价值投资 | >3%较好 |

### 1.3 DCF 估值模型代码

```python
import numpy as np

def dcf_valuation(fcf, growth_rate, discount_rate, terminal_growth, years=5):
    """
    DCF估值模型
    fcf: 当前自由现金流
    growth_rate: 前N年增长率
    discount_rate: 折现率（WACC）
    terminal_growth: 永续增长率
    years: 预测年数
    """
    present_values = []
    for i in range(1, years + 1):
        future_cf = fcf * (1 + growth_rate) ** i
        pv = future_cf / (1 + discount_rate) ** i
        present_values.append(pv)

    # 终值
    terminal_fcf = fcf * (1 + growth_rate) ** years * (1 + terminal_growth)
    terminal_value = terminal_fcf / (discount_rate - terminal_growth)
    pv_terminal = terminal_value / (1 + discount_rate) ** years

    total = sum(present_values) + pv_terminal
    return total

# 示例
result = dcf_valuation(100e8, 0.10, 0.08, 0.03, 5)
print(f"企业价值: {result/1e8:.2f}亿")
```

### 1.4 杜邦分析

```
ROE = 净利率 × 资产周转率 × 权益乘数

净利率 = 净利润 / 营收          (盈利能力)
资产周转率 = 营收 / 总资产      (运营效率)
权益乘数 = 总资产 / 净资产      (财务杠杆)
```

---

## 2. 技术面分析 (Technical Analysis)

### 2.1 K线形态速查

**单根K线：**
| 形态 | 特征 | 含义 |
|------|------|------|
| 大阳线 | 收盘>>开盘，无上下影 | 强势上涨 |
| 大阴线 | 开盘>>收盘，无上下影 | 强势下跌 |
| 十字星 | 开盘≈收盘，有上下影 | 多空平衡，变盘信号 |
| 锤子线 | 下影长，上影短或无 | 底部反转信号 |
| 吊颈线 | 下影长，上影短或无 | 顶部反转信号 |
| 倒锤子 | 上影长，下影短或无 | 底部反转 |
| 射击之星 | 上影长，下影短或无 | 顶部反转 |

**组合形态：**
| 形态 | 构成 | 含义 |
|------|------|------|
| 曙光初现 | 阴线+阳线(>阴线中位) | 底部反转 |
| 乌云盖顶 | 阳线+阴线(<阳线中位) | 顶部反转 |
| 红三兵 | 连续三根阳线 | 上涨趋势 |
| 三只乌鸦 | 连续三根阴线 | 下跌趋势 |
| 早晨之星 | 阴线+星+阳线 | 强烈底部反转 |
| 黄昏之星 | 阳线+星+阴线 | 强烈顶部反转 |

### 2.2 核心技术指标

#### MA (移动平均线)
```python
def calculate_ma(data, periods=[5, 10, 20, 60, 120, 250]):
    """计算多周期均线"""
    for p in periods:
        data[f'MA{p}'] = data['Close'].rolling(p).mean()
    return data
```

**均线系统的核心用法：**
- **多头排列**：MA5 > MA10 > MA20 > MA60（上升趋势）
- **空头排列**：MA5 < MA10 < MA20 < MA60（下跌趋势）
- **金叉**：短期均线上穿长期均线（买入信号）
- **死叉**：短期均线下穿长期均线（卖出信号）
- **格兰维八大买卖法则**

#### MACD (指数平滑异同移动平均线)
```python
def calculate_macd(data, fast=12, slow=26, signal=9):
    """计算MACD指标"""
    exp1 = data['Close'].ewm(span=fast, adjust=False).mean()
    exp2 = data['Close'].ewm(span=slow, adjust=False).mean()
    data['MACD_DIF'] = exp1 - exp2  # DIF线
    data['MACD_DEA'] = data['MACD_DIF'].ewm(span=signal, adjust=False).mean()  # DEA线
    data['MACD_HIST'] = 2 * (data['MACD_DIF'] - data['MACD_DEA'])  # 柱状线
    return data
```

**MACD核心用法：**
- DIF上穿DEA → 金叉（买入）
- DIF下穿DEA → 死叉（卖出）
- 柱状线由负转正 → 多头动能增强
- 柱状线由正转负 → 空头动能增强
- 顶背离/底背离 → 趋势反转信号

#### KDJ (随机指标)
```python
def calculate_kdj(data, n=9, m1=3, m2=3):
    """计算KDJ指标"""
    low_n = data['Low'].rolling(n).min()
    high_n = data['High'].rolling(n).max()
    rsv = (data['Close'] - low_n) / (high_n - low_n) * 100
    
    data['K'] = rsv.ewm(span=m1, adjust=False).mean()
    data['D'] = data['K'].ewm(span=m2, adjust=False).mean()
    data['J'] = 3 * data['K'] - 2 * data['D']
    return data
```

**KDJ核心用法：**
- K > D 且 K/D 向上 → 多头
- K < D 且 K/D 向下 → 空头
- K > 80 超买区
- K < 20 超卖区
- J > 100 或 J < 0 → 极端信号

#### RSI (相对强弱指标)
```python
def calculate_rsi(data, period=14):
    """计算RSI指标"""
    delta = data['Close'].diff()
    gain = delta.where(delta > 0, 0).rolling(period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(period).mean()
    rs = gain / loss
    data['RSI'] = 100 - (100 / (1 + rs))
    return data
```

**RSI核心用法：**
- RSI > 70 → 超买（可能回调）
- RSI < 30 → 超卖（可能反弹）
- RSI 50 上方 → 多头强势
- RSI 50 下方 → 空头强势
- RSI顶背离 → 下跌预警
- RSI底背离 → 上涨预警

#### BOLL (布林带)
```python
def calculate_boll(data, period=20, std_dev=2):
    """计算布林带"""
    data['BOLL_MID'] = data['Close'].rolling(period).mean()
    data['BOLL_STD'] = data['Close'].rolling(period).std()
    data['BOLL_UP'] = data['BOLL_MID'] + std_dev * data['BOLL_STD']
    data['BOLL_DN'] = data['BOLL_MID'] - std_dev * data['BOLL_STD']
    data['BOLL_WIDTH'] = data['BOLL_UP'] - data['BOLL_DN']  # 带宽
    data['BOLL_POS'] = (data['Close'] - data['BOLL_DN']) / data['BOLL_WIDTH']  # %b
    return data
```

**布林带核心用法：**
- 价格触及上轨 → 超买
- 价格触及下轨 → 超卖
- 带宽变窄（缩口）→ 即将变盘
- 带宽变宽（张口）→ 趋势加速
- %b > 1 → 价格在上轨之上（强势）
- %b < 0 → 价格在下轨之下（弱势）

---

## 3. Python 数据获取

### 3.1 A股数据 (AkShare)

```bash
pip install akshare
```

```python
import akshare as ak

# 获取A股日线
df = ak.stock_zh_a_hist(
    symbol="000001",    # 股票代码
    period="daily",
    start_date="20200101",
    end_date="20241231",
    adjust="qfq"        # 前复权
)

# 获取实时行情
spot = ak.stock_zh_a_spot_em()

# 获取行业板块
industry = ak.stock_board_industry_name_em()

# 获取概念板块
concept = ak.stock_board_concept_name_em()

# 获取龙虎榜
lhb = ak.stock_sse_summary()

# 获取财务报表
finance = ak.stock_financial_abstract_ths(symbol="000001")

# 获取北上资金
north = ak.stock_hsgt_north_net_flow_in_em()
```

### 3.2 美股数据 (yfinance)

```bash
pip install yfinance
```

```python
import yfinance as yf

# 获取个股数据
aapl = yf.download("AAPL", start="2020-01-01", end="2024-12-31")

# 获取A股通过港股通
# 代码格式：XXXXXX.SS（上证）/ XXXXXX.SZ（深证）
kweichow = yf.download("600519.SS", start="2020-01-01", end="2024-12-31")

# 获取多只股票
stocks = yf.download(["AAPL", "MSFT", "GOOGL"], start="2020-01-01")

# 获取财务数据
stock = yf.Ticker("AAPL")
info = stock.info          # 基本信息
financials = stock.financials  # 财务报表
balance = stock.balance_sheet  # 资产负债表
cashflow = stock.cashflow      # 现金流量表
```

### 3.3 K线图绘制

```bash
pip install mplfinance matplotlib
```

```python
import mplfinance as mpf
import yfinance as yf

# 获取数据
data = yf.download("600519.SS", start="2024-01-01", end="2024-12-31")

# 配置样式
style = mpf.make_mpf_style(
    base_mpf_style='charles',
    rc={'font.size': 10}
)

# 添加指标
apds = [
    mpf.make_addplot(data['Close'].rolling(20).mean(), color='blue', width=0.8),
    mpf.make_addplot(data['Close'].rolling(60).mean(), color='red', width=0.8),
]

# 绘制
mpf.plot(
    data,
    type='candle',
    style=style,
    title='贵州茅台 K线图',
    volume=True,
    addplot=apds,
    figsize=(12, 8),
    mav=(5, 10, 20),
    savefig='kweichow_moutai.png'
)
```

---

## 4. 完整分析框架

```python
import pandas as pd
import numpy as np
import yfinance as yf
import warnings
warnings.filterwarnings('ignore')

class StockAnalyzer:
    """股票综合分析工具"""
    
    def __init__(self, symbol, start_date, end_date):
        self.symbol = symbol
        self.data = yf.download(symbol, start=start_date, end=end_date)
        self.calculate_indicators()
        
    def calculate_indicators(self):
        """计算所有技术指标"""
        df = self.data
        
        # 价格派生
        df['Return'] = df['Close'].pct_change()
        df['Log_Return'] = np.log(df['Close'] / df['Close'].shift(1))
        df['Range'] = df['High'] - df['Low']
        df['True_Range'] = np.maximum(
            df['High'] - df['Low'],
            np.maximum(
                abs(df['High'] - df['Close'].shift(1)),
                abs(df['Low'] - df['Close'].shift(1))
            )
        )
        
        # 均线
        for p in [5, 10, 20, 60, 120]:
            df[f'MA{p}'] = df['Close'].rolling(p).mean()
        
        # MACD
        exp1 = df['Close'].ewm(span=12, adjust=False).mean()
        exp2 = df['Close'].ewm(span=26, adjust=False).mean()
        df['MACD_DIF'] = exp1 - exp2
        df['MACD_DEA'] = df['MACD_DIF'].ewm(span=9, adjust=False).mean()
        df['MACD_HIST'] = 2 * (df['MACD_DIF'] - df['MACD_DEA'])
        
        # RSI
        delta = df['Close'].diff()
        gain = delta.where(delta > 0, 0).rolling(14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
        rs = gain / loss
        df['RSI'] = 100 - (100 / (1 + rs))
        
        # KDJ
        low_n = df['Low'].rolling(9).min()
        high_n = df['High'].rolling(9).max()
        rsv = (df['Close'] - low_n) / (high_n - low_n) * 100
        df['K'] = rsv.ewm(span=3, adjust=False).mean()
        df['D'] = df['K'].ewm(span=3, adjust=False).mean()
        df['J'] = 3 * df['K'] - 2 * df['D']
        
        # 布林带
        df['BOLL_MID'] = df['Close'].rolling(20).mean()
        df['BOLL_STD'] = df['Close'].rolling(20).std()
        df['BOLL_UP'] = df['BOLL_MID'] + 2 * df['BOLL_STD']
        df['BOLL_DN'] = df['BOLL_MID'] - 2 * df['BOLL_STD']
        
        # ATR
        df['ATR'] = df['True_Range'].rolling(14).mean()
        
        # 成交量指标
        df['Volume_MA5'] = df['Volume'].rolling(5).mean()
        df['Volume_Ratio'] = df['Volume'] / df['Volume_MA5']
        df['OBV'] = (np.sign(df['Return']) * df['Volume']).cumsum()
        
    def get_signal_summary(self):
        """生成综合信号"""
        df = self.data
        latest = df.iloc[-1]
        signals = []
        
        # 均线信号
        if latest['Close'] > latest['MA5'] > latest['MA10'] > latest['MA20']:
            signals.append(('均线', '多头排列', 'strong_bull'))
        elif latest['Close'] < latest['MA5'] < latest['MA10'] < latest['MA20']:
            signals.append(('均线', '空头排列', 'strong_bear'))
        
        # MACD信号
        if df['MACD_DIF'].iloc[-1] > df['MACD_DEA'].iloc[-1]:
            signals.append(('MACD', '金叉状态', 'bull'))
        else:
            signals.append(('MACD', '死叉状态', 'bear'))
        
        # RSI信号
        if latest['RSI'] > 70:
            signals.append(('RSI', f'超买({latest["RSI"]:.1f})', 'bear'))
        elif latest['RSI'] < 30:
            signals.append(('RSI', f'超卖({latest["RSI"]:.1f})', 'bull'))
        else:
            signals.append(('RSI', f'中性({latest["RSI"]:.1f})', 'neutral'))
        
        # 布林带
        if latest['Close'] > latest['BOLL_UP']:
            signals.append(('布林带', '触及上轨', 'bear'))
        elif latest['Close'] < latest['BOLL_DN']:
            signals.append(('布林带', '触及下轨', 'bull'))
        else:
            signals.append(('布林带', '通道内运行', 'neutral'))
        
        return signals
    
    def summary(self):
        """打印分析摘要"""
        latest = self.data.iloc[-1]
        print(f"=== {self.symbol} 股票分析 ===")
        print(f"日期: {self.data.index[-1].date()}")
        print(f"收盘价: {latest['Close']:.2f}")
        print(f"涨跌幅: {self.data['Return'].iloc[-1]*100:.2f}%")
        print(f"成交量: {latest['Volume']:.0f}")
        print(f"20日波动率(年化): {self.data['Return'].rolling(20).std().iloc[-1]*np.sqrt(252)*100:.2f}%")
        print(f"\n--- 技术信号 ---")
        for name, signal, direction in self.get_signal_summary():
            emoji = '🟢' if 'bull' in direction else ('🔴' if 'bear' in direction else '⚪')
            print(f"  {emoji} {name}: {signal}")
```

---

## 5. A股特色指标

### 5.1 资金流向分析
- **主力净流入**：大单（>100万）的净买入额
- **散户净流入**：小单的净买入额
- **北向资金**：陆股通每日净买入

### 5.2 市场情绪指标
- **涨跌比**：上涨家数/下跌家数
- **涨停跌停比**：涨停家数/跌停家数
- **成交量比**：当日成交量/5日均量
- **融资融券余额**：市场杠杆水平

### 5.3 主力行为分析
- **筹码分布**：不同价格区间的持仓量
- **龙虎榜**：游资和机构买卖情况
- **大宗交易**：折溢价率
- **股东户数变化**：筹码集中/分散

---

## Common Pitfalls

1. **技术指标不是预测工具** — 指标只是历史数据的统计，不能预测未来
2. **单一指标信号不可靠** — 需要多指标共振确认
3. **忽视成交量** — 量价配合才有意义，无量突破可能是假突破
4. **A股复权问题** — 不复权影响技术分析，前复权影响估值计算，按需选择
5. **财务数据滞后** — 季报有1-3个月延迟，最新数据需关注业绩预告
6. **回测过拟合** — 在历史数据上完美不代表未来有效
7. **数据源可靠性** — 不同数据源可能有差异，交叉验证

## Verification Checklist

- [ ] 数据获取成功，缺失值已处理
- [ ] 前复权/后复权已正确选择
- [ ] 技术指标窗口期设置合理
- [ ] 多指标信号方向一致
- [ ] 成交量配合确认技术信号
- [ ] 基本面数据为最新报告期
- [ ] 估值指标与同行对比

> **免责声明**：本文档仅供学习和研究使用，不构成投资建议。股市有风险，投资需谨慎。
