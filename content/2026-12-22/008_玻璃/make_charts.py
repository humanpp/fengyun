# -*- coding: utf-8 -*-
"""《玻璃7周去库9.5%，价格还在1051元：三种燃料全在亏》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "浮法玻璃：去库与亏损并存",
        source="来源：隆众资讯、期货日报（2026-12-21）、光大期货（2026-12-22）。",
        punch="去库靠减产，涨价靠需求。",
        foot="说明：库存、产量为行业样本口径，价格为全国均价。")

    kpi_row(ax, [
        ("7周去库", "-9.5%", "671.4 万重量箱", RED),
        ("现货均价", "1,051元", "每吨，仍在回落", NAVY),
        ("日产量", "13.79万吨", "周产量同比 -10.61%", TEAL),
        ("库存同比", "+8.96%", "仍高于去年同期", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么去库了也不涨价", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("去库", "7 周少了 671 万重量箱，靠减产不是靠多卖"),
        ("需求", "1—11 月房屋竣工面积同比 -27.7%，订单池在缩"),
        ("供给", "日产量降到 13.79 万吨，湖北产线放水冷修"),
        ("利润", "三种燃料路线全线亏损，冷修要钱、停产更难"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.120, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "三种燃料",
        "浮法玻璃周均利润（每吨亏损）",
        source="来源：隆众资讯（2026-12-11 至 12-17，转引自东方财富期货）。",
        punch="三条路线，没有一条赚钱。",
        foot="说明：单位元/吨，取每吨亏损额，数值越大亏得越多。")

    vbars(ax, [
        ("天然气\n（元/吨）", 160.6, NAVY),
        ("煤\n（元/吨）", 144.6, TEAL),
        ("石油焦\n（元/吨）", 182.6, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.140, gap=0.105,
        scale=220.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "天然气每吨亏 160.6 元、煤 144.6 元、石油焦 182.6 元", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "亏损面全线铺开，说明问题在玻璃价格低于全行业成本线，不是某种燃料贵。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三种燃料")


def fig3():
    fig, ax = page(
        "三层账",
        "玻璃这条链谁在扛",
        source="来源：公开数据与机构调研整理。",
        punch="产能出清，是亏到有人撑不住才开始。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("供给端", NAVY, "减产换去库",
         "日产量回落到\n13.79 万吨，\n周产量同比\n-10.61%。湖\n北一条线放水\n冷修。7 周去\n库 9.5%。",
         "收缩", "冷修几千万，\n停产更难。"),
        ("需求端", RED, "竣工拖后腿",
         "1—11 月房地\n产开发投资\n-22.1%，新开\n工 -24.8%，\n竣工 -27.7%。\n北方冬季施工\n减少，淡季更\n淡。",
         "偏冷", "订单池子在\n缩。"),
        ("成本端", TEAL, "纯碱与燃料",
         "天然气、煤、\n石油焦三条线\n全亏。重碱\n1,006 元/吨\n（+17）；纯\n碱开工 77.49%，\n成本仍在下\n移。",
         "挤压", "成本降了也\n未必涨价。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
