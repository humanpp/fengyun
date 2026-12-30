# -*- coding: utf-8 -*-
"""《十几家钛白粉厂集体涨1000元，价格还比去年低3%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "钛白粉 2026 年 12 月：集体涨价",
        source="来源：Mysteel、生意社（2026-12）。",
        punch="涨 1000 元，价格还比去年低 3%。",
        foot="说明：出厂价为市场主流区间；同比取自生意社口径。")

    kpi_row(ax, [
        ("龙佰等涨价幅度", "+1000 元/吨", "国际 +150 美元/吨", RED),
        ("钛白粉现货价", "13320 元/吨", "同比 -3.06%", NAVY),
        ("11 月出口量", "18.28 万吨", "同比 +20.09%、环比 -9.03%", TEAL),
        ("攀枝花 46% 钛精矿", "890—960 元/吨", "较 6 月高点跌超 36%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么这时候发涨价函：四件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("成本", "钛精矿逼近中小选厂 900 元停产线，跌无可跌"),
        ("出口", "11 月出口同比 +20%，外贸订单有所增加"),
        ("心态", "行业普遍薄利，发函是「底到了」的信号"),
        ("现实", "实际成交一单一议，涨价函不等于成交价"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "钛精矿",
        "攀枝花 46% 钛精矿价格（元/吨）",
        source="来源：Mysteel（2026-12）。",
        punch="从 6 月 1450 跌到 925，跌超 36%。",
        foot="说明：12 月取 890—960 元/吨的中值；6 月高点取 1450—1500 元的中值。")

    vbars(ax, [
        ("2026 年 6 月高点", 1475, SLATE),
        ("2026 年 12 月", 925, RED),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.200, gap=0.110,
        scale=1800.0, label_size=7.8, value_size=10.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "矿价逼近 900 元/吨的停产线，再跌矿就不采了",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "原料跌无可跌，钛白粉厂才敢集中发涨价函；成本端也给了「底」的信号。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_钛精矿")


def fig3():
    fig, ax = page(
        "三层账",
        "钛白粉这条链：钛矿、钛白粉厂、涂料",
        source="来源：公开资料（2026-12）。",
        punch="矿跌 36%、粉涨 1000 元，涂料还没接。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("钛矿", NAVY, "跌到成本线",
         "攀枝花 46%\n890—960 元；\n较 6 月跌\n超 36%；\n逼近中小选厂\n900 元停产线；\n莫桑比克矿\n1060—1150\n元；\n硫酸同期下行。",
         "卡点", "成本触底"),
        ("钛白粉厂", RED, "想涨价",
         "十余家发函、\n涨 1000 元/吨；\n金红石\n11800—13500；\n硫酸法/氯化法\n分化；\n外购矿、\n小规模企业\n薄利或亏损；\n实际一单一议。",
         "卡点", "产能过剩"),
        ("涂料", TEAL, "不接涨价",
         "涂料是最大\n下游；\n2026 年底\n涂料、塑料\n处在淡季；\n地产弱、装修少；\n按需采购、\n刚需压价；\n涨价能否落地\n要看开春订单。",
         "结果", "需求偏弱"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
