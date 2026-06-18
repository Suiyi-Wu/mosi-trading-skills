---
name: quant-analysis
description: "Complete quantitative analysis framework: backtesting engines (Backtrader, Zipline, VNPY, Qlib), strategy types (trend-following, mean-reversion, statistical arbitrage, event-driven), factor models (Fama-French multi-factor), ML/AI applications in quant trading, with full Python implementations."
version: 1.0.0
author: 墨斯 (Mòsī)
license: MIT
metadata:
  hermes:
    tags: [quant, quantitative, backtesting, factor-model, machine-learning, python, backtrader, vnpy]
    related_skills: [stock-analysis, trading-skills, daban-techniques]
---

# 量化分析 (Quantitative Analysis) 完整指南

## Overview

系统性量化交易知识库，覆盖回测框架、策略开发、因子模型、机器学习在量化中的应用，以及A股量化实践。包含可直接使用的Python代码示例。

## When to Use

- 用户需要搭建量化回测框架
- 用户询问因子模型（Fama-French等）的原理
- 用户需要实现特定策略（趋势跟踪、均值回归、配对交易等）
- 用户想了解机器学习/深度学习在量化中的应用
- 用户需要A股量化的数据源和实盘接口信息

---

## 1. 量化框架对比

| 框架 | 语言 | 实盘 | AI支持 | A股支持 | 学习曲线 | 推荐场景 |
|------|------|------|--------|---------|---------|---------|
| **Backtrader** | Python | 有限 | 手动 | 需适配 | 中等 | 个人策略研究和回测 |
| **Zipline** | Python | 有限 | 手动 | 需适配 | 中等 | 因子研究（与PyFolio集成） |
| **VNPY** | Python | ✅ | 手动 | ✅原生 | 陡峭 | A股/期货实盘交易 |
| **Qlib** | Python | ✗ | ✅原生 | ✅原生 | 陡峭 | AI选股模型研究 |
| **掘金量化** | Python/C++ | ✅ | 手动 | ✅ | 中等 | 专业量化交易 |

---

## 2. Backtrader 回测框架

### 2.1 基础回测模板

```python
import backtrader as bt

class MyStrategy(bt.Strategy):
    """自定义策略"""
    
    params = (
        ('param1', 10),  # 策略参数
        ('param2', 30),
    )
    
    def __init__(self):
        # 初始化指标
        self.sma1 = bt.ind.SMA(period=self.p.param1)
        self.sma2 = bt.ind.SMA(period=self.p.param2)
        self.crossover = bt.ind.CrossOver(self.sma1, self.sma2)
        
    def next(self):
        """每根K线调用一次"""
        if not self.position:  # 没有持仓
            if self.crossover > 0:  # 金叉买入
                self.buy(size=100)
        else:  # 有持仓
            if self.crossover < 0:  # 死叉卖出
                self.close()

def run_backtest():
    """运行回测"""
    cerebro = bt.Cerebro()
    
    # 添加数据
    data = bt.feeds.YahooFinanceData(
        dataname='600519.SS',
        fromdate='2020-01-01',
        todate='2023-12-31'
    )
    cerebro.adddata(data)
    
    # 添加策略
    cerebro.addstrategy(MyStrategy)
    
    # 设置初始资金和佣金
    cerebro.broker.setcash(100000.0)
    cerebro.broker.setcommission(commission=0.0003)  # 万三
    
    # 添加分析器
    cerebro.addanalyzer(bt.analyzers.SharpeRatio, _name='sharpe')
    cerebro.addanalyzer(bt.analyzers.DrawDown, _name='drawdown')
    cerebro.addanalyzer(bt.analyzers.Returns, _name='returns')
    cerebro.addanalyzer(bt.analyzers.TradeAnalyzer, _name='trades')
    
    # 运行
    print(f'初始资金: {cerebro.broker.getvalue():.2f}')
    results = cerebro.run()
    print(f'最终资金: {cerebro.broker.getvalue():.2f}')
    
    # 分析结果
    strat = results[0]
    print(f'\n夏普比率: {strat.analyzers.sharpe.get_analysis()}')
    print(f'回撤: {strat.analyzers.drawdown.get_analysis()}')
    print(f'收益: {strat.analyzers.returns.get_analysis()}')
    
    # 绘图
    # cerebro.plot()
```

### 2.2 自定义回测引擎

```python
import numpy as np
import pandas as pd

class BacktestEngine:
    """通用回测引擎"""
    
    def __init__(self, data, initial_capital=100000, commission=0.0003, slippage=0.001):
        self.data = data
        self.initial_capital = initial_capital
        self.commission = commission  # 佣金率
        self.slippage = slippage  # 滑点
        self.results = None
        
    def run(self, signals):
        """
        运行回测
        signals: DataFrame, Signal列包含(1=买入, -1=卖出, 0=持有)
        """
        df = self.data.copy()
        df['Signal'] = signals
        df['Position'] = df['Signal'].shift(1)  # 次日开盘执行
        
        # 日收益率
        df['Return'] = df['Close'].pct_change()
        
        # 策略收益率（含滑点）
        df['Slippage_Cost'] = df['Position'].diff().abs() * self.slippage
        df['Strategy_Return'] = df['Position'] * df['Return'] - df['Slippage_Cost']
        
        # 扣除佣金
        df['Trade'] = df['Position'].diff().abs()
        df['Commission_Cost'] = df['Trade'] * self.commission * 2
        df['Net_Return'] = df['Strategy_Return'] - df['Commission_Cost']
        
        # 净值曲线
        df['Equity'] = self.initial_capital * (1 + df['Net_Return']).cumprod()
        
        self.results = df
        return self.metrics()
    
    def metrics(self):
        """计算绩效指标"""
        df = self.results
        equity = df['Equity']
        
        total_return = equity.iloc[-1] / self.initial_capital - 1
        n_years = len(df) / 252
        annual_return = (1 + total_return) ** (1/n_years) - 1 if n_years > 0 else 0
        
        # 最大回撤
        peak = equity.cummax()
        drawdown = (equity - peak) / peak
        max_dd = drawdown.min()
        
        # 夏普比率
        daily_ret = df['Net_Return'].dropna()
        sharpe = np.sqrt(252) * daily_ret.mean() / daily_ret.std() if daily_ret.std() > 0 else 0
        
        # 胜率
        trades = df[df['Trade'] > 0]
        win_rate = len(df[df['Net_Return'] > 0]) / len(trades) if len(trades) > 0 else 0
        
        # 卡玛比率
        calmar = annual_return / abs(max_dd) if max_dd != 0 else 0
        
        return {
            '总收益率': f'{total_return*100:.2f}%',
            '年化收益率': f'{annual_return*100:.2f}%',
            '最大回撤': f'{max_dd*100:.2f}%',
            '夏普比率': f'{sharpe:.2f}',
            '卡玛比率': f'{calmar:.2f}',
            '胜率': f'{win_rate*100:.1f}%',
            '总交易次数': len(trades),
        }
```

---

## 3. 策略类型

### 3.1 趋势跟踪 (Trend Following)

```python
class TrendFollowing:
    def __init__(self, fast=20, slow=50, volume_factor=1.5):
        self.fast = fast
        self.slow = slow
        self.volume_factor = volume_factor
        
    def generate_signals(self, data):
        df = data.copy()
        df['MA_Fast'] = df['Close'].rolling(self.fast).mean()
        df['MA_Slow'] = df['Close'].rolling(self.slow).mean()
        df['Vol_MA'] = df['Volume'].rolling(self.fast).mean()
        
        # 均线金叉 + 放量确认
        df['Signal'] = 0
        df.loc[
            (df['MA_Fast'] > df['MA_Slow']) & 
            (df['Volume'] > df['Vol_MA'] * self.volume_factor),
            'Signal'
        ] = 1
        df.loc[df['MA_Fast'] <= df['MA_Slow'], 'Signal'] = -1
        
        return df['Signal']
```

### 3.2 均值回归 (Mean Reversion)

```python
class MeanReversion:
    def __init__(self, period=20, entry_std=2.0, exit_std=0.5):
        self.period = period
        self.entry_std = entry_std
        self.exit_std = exit_std
        
    def generate_signals(self, data):
        df = data.copy()
        df['MA'] = df['Close'].rolling(self.period).mean()
        df['Std'] = df['Close'].rolling(self.period).std()
        
        # Z-score
        df['Z'] = (df['Close'] - df['MA']) / df['Std']
        
        df['Signal'] = 0
        df.loc[df['Z'] < -self.entry_std, 'Signal'] = 1  # 超卖买入
        df.loc[df['Z'] > self.entry_std, 'Signal'] = -1  # 超买卖出
        df.loc[df['Z'].abs() < self.exit_std, 'Signal'] = 0  # 回归平仓
        
        return df['Signal']
```

### 3.3 统计套利 - 配对交易

```python
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from statsmodels.tsa.stattools import coint

def pair_trading(stock1, stock2, data1, data2, entry_z=2.0):
    """
    配对交易策略
    stock1, stock2: 股票代码
    data1, data2: 价格序列
    entry_z: 入场Z-score阈值
    """
    # 协整检验
    score, pvalue, _ = coint(data1, data2)
    is_cointegrated = pvalue < 0.05
    
    # 计算对冲比率
    model = LinearRegression()
    model.fit(data1.values.reshape(-1, 1), data2.values.reshape(-1, 1))
    hedge_ratio = model.coef_[0][0]
    
    # 价差
    spread = data2 - hedge_ratio * data1
    zscore = (spread - spread.rolling(60).mean()) / spread.rolling(60).std()
    
    # 信号
    signals = pd.DataFrame(index=data1.index)
    signals['Pair'] = f'{stock1}-{stock2}'
    signals['Cointegrated'] = is_cointegrated
    signals['Hedge_Ratio'] = hedge_ratio
    signals['Z_Score'] = zscore
    signals['Spread'] = spread
    
    # 当z-score超过阈值时开仓，回归到0平仓
    signals['Position_1'] = 0  # stock1仓位
    signals['Position_2'] = 0  # stock2仓位
    
    long_entry = zscore < -entry_z
    short_entry = zscore > entry_z
    
    signals.loc[long_entry, 'Position_1'] = 1  # 买入stock1
    signals.loc[long_entry, 'Position_2'] = -1  # 卖出stock2
    
    signals.loc[short_entry, 'Position_1'] = -1  # 卖出stock1
    signals.loc[short_entry, 'Position_2'] = 1  # 买入stock2
    
    return signals
```

### 3.4 回测过拟合防范

```python
def walk_forward_analysis(data, strategy_class, param_grid, window=252, step=63):
    """
    Walk-Forward 分析：滚动回测避免过拟合
    window: 训练窗口（交易日）
    step: 测试窗口
    """
    results = []
    
    for i in range(window, len(data), step):
        train = data[i-window:i]
        test = data[i:min(i+step, len(data))]
        
        # 在训练集上找最优参数
        best_sharpe = -np.inf
        best_params = None
        
        for params in param_grid:
            engine = BacktestEngine(train)
            strategy = strategy_class(**params)
            signals = strategy.generate_signals(train)
            metrics = engine.run(signals)
            sharpe = float(metrics['夏普比率'])
            
            if sharpe > best_sharpe:
                best_sharpe = sharpe
                best_params = params
        
        # 在测试集上验证
        engine = BacktestEngine(test)
        strategy = strategy_class(**best_params)
        signals = strategy.generate_signals(test)
        metrics = engine.run(signals)
        
        results.append({
            'window': f'{i-window}-{i}',
            'test_period': f'{i}-{min(i+step, len(data))}',
            'best_params': best_params,
            'train_sharpe': best_sharpe,
            'test_sharpe': metrics['夏普比率'],
            'test_return': metrics['总收益率'],
        })
    
    return pd.DataFrame(results)
```

---

## 4. 因子模型

### 4.1 Fama-French 多因子模型

```python
import pandas as pd
import numpy as np
from scipy import stats

def fama_french_regression(returns, market_returns, smb, hml):
    """
    Fama-French 三因子回归
    returns: 个股收益率序列
    market_returns: 市场收益率
    smb: 规模因子
    hml: 价值因子
    """
    X = pd.DataFrame({
        'Market': market_returns,
        'SMB': smb,
        'HML': hml
    }).dropna()
    y = returns.loc[X.index]
    
    X = sm.add_constant(X)
    model = sm.OLS(y, X).fit()
    
    return {
        'alpha': model.params['const'],
        'alpha_pvalue': model.pvalues['const'],
        'beta_market': model.params['Market'],
        'beta_smb': model.params['SMB'],
        'beta_hml': model.params['HML'],
        'r_squared': model.rsquared,
        'model': model
    }
```

### 4.2 A股常见因子

| 因子类别 | 因子 | 计算方法 |
|---------|------|---------|
| **价值** | PE倒数 | 1/市盈率 |
| **价值** | PB倒数 | 1/市净率 |
| **动量** | 动量 | 过去12月收益率(除最近1月) |
| **反转** | 短期反转 | 过去20日收益率 |
| **质量** | ROE | 净利润/净资产 |
| **质量** | 毛利率 | (营收-成本)/营收 |
| **成长** | 营收增长 | (本期营收-上期营收)/上期营收 |
| **低波** | 低波动 | 过去60日日收益率标准差 |
| **流动性** | 换手率 | 成交量/流通股本 |

### 4.3 多因子选股模型

```python
class MultiFactorModel:
    """多因子选股模型"""
    
    def __init__(self):
        self.factors = {}
        self.weights = {}
        
    def add_factor(self, name, data, weight=1.0):
        """
        添加因子并进行标准化处理
        1. 去极值 (MAD)
        2. 标准化 (Z-score)
        3. 行业中性化
        """
        # 去极值
        median = data.median()
        mad = (data - median).abs().median()
        cap = 5 * mad
        data_clean = data.clip(median - cap, median + cap)
        
        # 标准化
        zscore = (data_clean - data_clean.mean()) / data_clean.std()
        
        self.factors[name] = zscore
        self.weights[name] = weight
        return self
    
    def composite_score(self, industry_neutral=False, industry_dummies=None):
        """合成因子得分"""
        scores = pd.DataFrame(self.factors)
        weights = pd.Series(self.weights)
        
        # 加权
        composite = scores.dot(weights) / weights.sum()
        
        # 行业中性化（如果有行业信息）
        if industry_neutral and industry_dummies is not None:
            from sklearn.linear_model import LinearRegression
            model = LinearRegression()
            model.fit(industry_dummies, composite)
            composite = composite - model.predict(industry_dummies)
        
        # 最终标准化
        composite = (composite - composite.mean()) / composite.std()
        return composite
    
    def select_stocks(self, date, universe, top_n=50):
        """
        选股：返回前top_n和后top_n
        """
        scores = self.composite_score()
        ranked = scores.sort_values(ascending=False)
        
        long = ranked.head(top_n)
        short = ranked.tail(top_n) if self.allow_short else None
        
        return [scores.index.get_loc(idx) for idx in long.index]
```

---

## 5. 机器学习在量化中的应用

### 5.1 LightGBM 选股模型

```python
import lightgbm as lgb
from sklearn.model_selection import train_test_split

class LGBMStockSelector:
    """LightGBM 选股模型"""
    
    def __init__(self, params=None):
        self.params = params or {
            'objective': 'regression',
            'metric': 'rmse',
            'boosting_type': 'gbdt',
            'num_leaves': 31,
            'learning_rate': 0.05,
            'feature_fraction': 0.8,
            'bagging_fraction': 0.8,
            'bagging_freq': 5,
            'verbose': -1
        }
        self.model = None
        self.feature_importance = None
        
    def train(self, X, y, valid_split=0.3):
        """训练模型"""
        X_train, X_valid, y_train, y_valid = train_test_split(
            X, y, test_size=valid_split, shuffle=False
        )
        
        train_data = lgb.Dataset(X_train, label=y_train)
        valid_data = lgb.Dataset(X_valid, label=y_valid)
        
        self.model = lgb.train(
            self.params,
            train_data,
            valid_sets=[train_data, valid_data],
            num_boost_round=500,
            callbacks=[lgb.early_stopping(50), lgb.log_evaluation(0)]
        )
        
        self.feature_importance = pd.DataFrame({
            'feature': X.columns,
            'importance': self.model.feature_importance()
        }).sort_values('importance', ascending=False)
        
        return self
    
    def predict(self, X):
        """预测下期收益率"""
        return self.model.predict(X, num_iteration=self.model.best_iteration)
```

### 5.2 LSTM 时间序列预测

```python
import torch
import torch.nn as nn

class StockLSTM(nn.Module):
    """LSTM 股价预测模型"""
    
    def __init__(self, input_size=10, hidden_size=64, num_layers=2, dropout=0.2):
        super().__init__()
        self.lstm = nn.LSTM(
            input_size=input_size,
            hidden_size=hidden_size,
            num_layers=num_layers,
            batch_first=True,
            dropout=dropout
        )
        self.fc = nn.Sequential(
            nn.Linear(hidden_size, 32),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(32, 1)
        )
        
    def forward(self, x):
        out, (h_n, c_n) = self.lstm(x)
        last = out[:, -1, :]
        pred = self.fc(last)
        return pred
```

---

## 6. A股量化实践

### 6.1 数据源

| 数据源 | API | 费用 | 推荐用途 |
|--------|-----|------|---------|
| AkShare | Python库 | 免费 | 快速获取各类A股数据 |
| Tushare Pro | REST API | 积分制 | 专业量化数据 |
| PolyAPI | Python库 | 免费 | 多因子数据 |
| Wind | 终端 | 付费 | 机构标准 |
| Choice | 终端 | 付费 | 个人专业版 |

### 6.2 实盘接口

| 平台 | 资金门槛 | 语言 | 费用 |
|------|---------|------|------|
| **QMT (迅投)** | 50万 | Python | 券商免费 |
| **PTrade** | 100万 | Python | 券商免费 |
| **VNPY + CTP** | 开源 | Python | 期货免费 |
| **掘金量化** | 50万 | Python/C++ | 免费 |

### 6.3 AkShare 数据获取

```python
import akshare as ak

# A股日线
df = ak.stock_zh_a_hist(symbol="000001", period="daily",
                        start_date="20200101", end_date="20241231",
                        adjust="qfq")

# 实时行情
spot = ak.stock_zh_a_spot_em()

# 指数成分股
hs300 = ak.stock_zh_index_components_em(symbol="000300")

# 行业板块
industry = ak.stock_board_industry_name_em()

# 龙虎榜
lhb = ak.stock_sse_summary()

# 大宗交易
block = ak.stock_dzjy_mrmx()

# 融资融券
margin = ak.stock_margin_detail_szse()
```

---

## Common Pitfalls

1. **过拟合** — 参数越多越容易过拟合，坚持样本外测试和Walk-Forward分析
2. **前视偏差** — 回测中使用未来数据是最隐蔽的错误，严格使用shift()
3. **交易成本低估** — A股实际成本（佣金+印花税+滑点）常在千1~千2
4. **幸存者偏差** — 回测只考虑现存股票会高估收益，需包含退市股
5. **模型失效** — 量化策略有生命周期，需持续监控和更新
6. **实盘与回测差距** — 实盘要考虑冲击成本、交易延迟、心理因素
7. **策略复杂度** — 简单策略往往比复杂策略更稳健

## Verification Checklist

- [ ] 回测数据包含完整的交易成本（佣金+印花税+滑点）
- [ ] 已做Walk-Forward分析（非简单单一回测）
- [ ] 策略在样本外数据上表现一致
- [ ] 最大回撤在可接受范围内（建议<20%）
- [ ] 夏普比率>1（日频）、>0.5（月频）
- [ ] 因子有经济学逻辑支撑（非纯数据挖掘）
- [ ] 实盘前已做至少1个月的模拟盘验证

> **免责声明**：本文档仅供学习和研究使用，不构成投资建议。量化交易涉及真实资金，风险自负。
