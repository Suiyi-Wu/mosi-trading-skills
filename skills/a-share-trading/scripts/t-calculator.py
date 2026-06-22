#!/usr/bin/env python3
"""
做T计算器 — 正T/反T收益计算 + 操作建议
用法：python3 t-calculator.py --price 7.65 --shares 1000 --trend 震荡
      python3 t-calculator.py --price 16.82 --shares 400 --trade 200 --buy 16.50 --sell 16.80
"""

import argparse

def calc_t_profit(price, hold_shares, trade_shares, buy_price, sell_price):
    """计算单次做T的收益"""
    gross = (sell_price - buy_price) * trade_shares
    
    buy_fee = max(buy_price * trade_shares * 0.00025, 5)
    sell_fee = max(sell_price * trade_shares * 0.00025, 5)
    stamp = sell_price * trade_shares * 0.0005
    total_fee = buy_fee + sell_fee + stamp
    
    net = gross - total_fee
    min_diff = total_fee / trade_shares
    
    print(f"\n{'='*45}")
    print(f"  做T收益计算")
    print(f"{'='*45}")
    print(f"  股数: {trade_shares}股")
    print(f"  买入价: {buy_price:.2f} → 卖出价: {sell_price:.2f}")
    print(f"  差价: {sell_price-buy_price:.3f}元/股 ({((sell_price-buy_price)/buy_price*100):.2f}%)")
    print(f"  {'─'*35}")
    print(f"  毛利: {gross:+.2f}元")
    print(f"  费用: 买入佣金{buy_fee:.2f}+卖出佣金{sell_fee:.2f}+印花税{stamp:.2f}")
    print(f"  总费用: {total_fee:.2f}元")
    print(f"  {'─'*35}")
    print(f"  🏆 净收益: {net:+.2f}元" if net > 0 else f"  ❌ 净收益: {net:.2f}元（亏本）")
    print(f"  最低保本差价: {min_diff:.3f}元/股")
    
    if net > 0:
        daily_return = net / (buy_price * trade_shares) * 100
        print(f"  收益率: {daily_return:.3f}%（单次）")
    print(f"{'='*45}\n")
    return net


def suggest_t(price, shares, trend='震荡'):
    """根据持股和趋势给出建议"""
    print(f"\n{'='*45}")
    print(f"  做T策略建议")
    print(f"{'='*45}")
    print(f"  当前价: {price:.2f}  持股: {shares}股  趋势: {trend}")
    print(f"{'─'*45}")
    
    if shares <= 100:
        max_trade = 100 if trend != '强势' else 0
        print(f"  ⚠️ 只有{shares}股，做T空间有限")
        
        if trend == '弱势':
            print(f"  ✅ 推荐: 清仓式反T")
            sell_p = price * 1.015
            buy_p = price * 0.98
            print(f"     卖出价≈{sell_p:.2f}(+1.5%) → 接回价≈{buy_p:.2f}(-2%)")
            calc_t_profit(price, shares, shares, buy_p, sell_p)
        elif trend == '震荡':
            print(f"  ✅ 推荐: 等回踩-1.5%~-2%做正T 或 清仓式反T")
            buy_p = price * 0.985
            sell_p = price * 1.01
            print(f"     买点≈{buy_p:.2f}(-1.5%) → 卖点≈{sell_p:.2f}(+1%)")
            calc_t_profit(price, shares, shares, buy_p, sell_p)
        else:
            print(f"  ✅ 推荐: 持股不动，吃主升浪")
        return
    
    max_trade = min(shares // 2, 1000)
    suggested_trade = shares // 2 // 100 * 100
    if suggested_trade < 100:
        suggested_trade = 100
    
    print(f"  建议做T: {suggested_trade}股 (底仓{shares}股的一半)")
    print(f"  {'─'*35}")
    
    if trend == '震荡':
        buy_target = round(price * 0.985, 2)
        sell_target = round(price * 1.01, 2)
        print(f"  🟢 正T方案（先买后卖）:")
        print(f"     买点: {buy_target} (-1.5%)")
        print(f"     卖点: {sell_target} (+1%)")
        calc_t_profit(price, shares, suggested_trade, buy_target, sell_target)
        
        print(f"  🔄 反T方案（先卖后买）:")
        r_sell = round(price * 1.02, 2)
        r_buy = round(price * 0.99, 2)
        print(f"     卖点: {r_sell} (+2%)")
        print(f"     接回: {r_buy} (-1%)")
        calc_t_profit(price, shares, suggested_trade, r_buy, r_sell)
        
    elif trend == '弱势':
        r_sell = round(price * 1.02, 2)
        r_buy = round(price * 0.985, 2)
        print(f"  🟢 正T方案（等超卖反弹）:")
        print(f"     买点: {round(price*0.97, 2)} (-3%)")
        print(f"     卖点: {round(price*0.99, 2)} (-1%)")
        calc_t_profit(price, shares, suggested_trade, price*0.97, price*0.99)
        
        print(f"  🔴 反T方案（推荐，弱势做反T）:")
        print(f"     卖点: {r_sell} (+2%)")
        print(f"     接回: {r_buy} (-1.5%)")
        calc_t_profit(price, shares, suggested_trade, r_buy, r_sell)
        
    elif trend == '强势':
        buy_target = round(price * 0.99, 2)
        sell_target = round(price * 1.025, 2)
        print(f"  🟢 正T方案（推荐，强势做正T）:")
        print(f"     买点: {buy_target} (-1%)")
        print(f"     卖点: {sell_target} (+2.5%)")
        calc_t_profit(price, shares, suggested_trade, buy_target, sell_target)


def min_diff_for_stock(price, shares):
    """计算不同做T股数下的最低差价"""
    print(f"\n{'='*45}")
    print(f"  做T成本分析")
    print(f"{'='*45}")
    print(f"  股价: {price:.2f}")
    print(f"{'─'*45}")
    
    for trade_shares in [100, 200, 300, 500, 1000]:
        if trade_shares > shares:
            break
        buy_fee = max(price * trade_shares * 0.00025, 5)
        sell_fee = max(price * trade_shares * 0.00025, 5)
        stamp = price * trade_shares * 0.0005
        total_fee = buy_fee + sell_fee + stamp
        min_diff = total_fee / trade_shares
        
        # 按0.01元阶梯计算的收益
        profit_1cent = (0.01 * trade_shares) - total_fee
        
        print(f"  做T{trade_shares:>4}股 | 总费用{total_fee:>5.2f}元 | 保本差价{min_diff:.4f}元 | 赚1分钱差价: {profit_1cent:+.2f}元")
    
    print(f"{'='*45}\n")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='A股做T计算器')
    parser.add_argument('--price', type=float, required=True, help='股票当前价')
    parser.add_argument('--shares', type=int, required=True, help='持股数')
    parser.add_argument('--trend', choices=['震荡', '弱势', '强势'], default='震荡', help='趋势判断')
    parser.add_argument('--trade', type=int, help='做T股数（可选）')
    parser.add_argument('--buy', type=float, help='买入价（可选）')
    parser.add_argument('--sell', type=float, help='卖出价（可选）')
    
    args = parser.parse_args()
    
    if args.trade and args.buy and args.sell:
        calc_t_profit(args.price, args.shares, args.trade, args.buy, args.sell)
    else:
        min_diff_for_stock(args.price, args.shares)
        suggest_t(args.price, args.shares, args.trend)
