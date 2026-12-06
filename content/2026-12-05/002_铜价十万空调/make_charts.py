# -*- coding: utf-8 -*-
"""《铜价站上十万，一台空调为什么贵了 300 块》配套图表

事实口径（我的钢铁网 2026-12-04；长江铜业网 2026-12；电缆宝红本价）：
  · 铜占空调成本 20%—30%；每涨 1 万元/吨，1.5 匹成本 +200—300 元。
  · 现货 100586 元/吨（12-03），周 +6.10%。
  · R32 4.4→6.4 万元/吨；ABS 8000→1.26 万元/吨。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "一台空调里的铜",
        "铜价每涨 1 万元/吨，1.5 匹空调成本多 200—300 元",
        source="来源：我的钢铁网 2026-12-04；机构测算，经其引用。",
        punch="铜不是「用一点」，是「用很多」。",
        foot="说明：成本增量为机构测算，随机型、匹数、铜管长度差异较大。")

    kpi_row(ax, [
        ("铜占空调成本", "20-30%", "整机成本口径", RED),
        ("每涨 1 万元/吨", "200-300元", "单台 1.5 匹成本增量", NAVY),
        ("现货铜价", "10.06万", "元/吨，周涨 6.10%", SLATE),
    ], x0=0.045, y=0.590, w_each=0.270, h=0.150, gap=0.030)

    card(ax, 0.045, 0.320, 0.900, 0.195, LIGHT, face="white")
    ax.text(0.068, 0.482, "从 9.6 万涨回 10 万，成本多了多少", fontsize=8.6,
            color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.464, 0.464], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.424, "11 月 27 日一度跌至 96390 元/吨，较 10 月末跌约 12%；",
            fontsize=8.0, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "12 月 3 日回到 100586 元/吨——一台 1.5 匹空调多花 80—120 元。",
            fontsize=7.9, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_一台空调的铜")


def fig2():
    fig, ax = page(
        "四样材料，各涨各的",
        "家电成本不是「铜价一家独大」",
        source="来源：我的钢铁网、同花顺 2026-12-03/04；中信建投研报。",
        punch="你盯着铜，另外三样在背后补刀。",
        foot="说明：铜铝钢塑四类合计约占家电总成本 40%。")

    columns(ax, [
        ("铜", RED, "占比最高",
         "· 现货 10.06 万元/吨\n"
         "· 占空调成本 20—30%\n"
         "· 周涨 6.10%",
         "特点", "波动最直接\n传导最快"),
        ("铝与钢", SLATE, "基数大",
         "· 铝 22620 元/吨\n"
         "· 螺纹钢 3155 元/吨\n"
         "· 铝周跌 0.46%",
         "特点", "单看不动\n合起来不小"),
        ("R32 制冷剂", RED, "涨得最凶",
         "· 年初 4.4 万元/吨\n"
         "· 11 月 6.4 万元/吨\n"
         "· 涨幅逾四成",
         "特点", "单一材料里\n涨幅最大"),
        ("ABS 塑料", TEAL, "反弹最快",
         "· 低点 8000 元/吨\n"
         "· 11 月 1.26 万元/吨\n"
         "· 反弹约 57%",
         "特点", "占比不大\n但方向相反"),
    ], y=0.350, h=0.400, x0=0.045, gap=0.025, w=0.209)

    save(fig, "图2_四样材料")


def fig3():
    fig, ax = page(
        "铜价的底，是三个因素垫起来的",
        "矿紧、冶炼收缩、库存低位",
        source="来源：长江铜业网 2026-12；五矿期货有色金属早报 2026-12-04。",
        punch="这是「底」，不是「顶」。",
        foot="说明：库存数据分 SMM、上期所、LME 三个口径，未做换算。")

    flow(ax, [
        ("矿端紧张", "铜精矿加工费\nTC 转负", RED),
        ("冶炼收缩", "奥鲁比斯检修\n潜在减产 5.5 万吨", SLATE),
        ("库存低位", "SMM 全国\n5.39 万吨", NAVY),
        ("价格有底", "但能站多高\n看需求接不接", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "支撑铜价的，是刚需底盘", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("电网", "投资维持用铜刚需，是现货在 10 万元上方守住升水的基础。"),
        ("新能源车", "单车用铜量高于燃油车，增量稳定但不爆发。"),
        ("家电", "铜占空调成本 20%—30%，是价格最敏感的终端。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.156, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_为什么没大涨")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
