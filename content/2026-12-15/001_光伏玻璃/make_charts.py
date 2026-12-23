# -*- coding: utf-8 -*-
"""《光伏玻璃冷修了一半生产线，价格反而涨回了年内新高》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "三分之一停着",
        "293 条线，在产 192 条",
        source="来源：瑞达期货、玻璃工业网、卓创资讯 2026。",
        punch="冷修占在产产能 30.81%。",
        foot="说明：日熔量单位为吨/日，含堵窑、降负荷等不同减产方式。")

    kpi_row(ax, [
        ("在产日熔量", "69,950 吨", "年内冷修 21,550 吨", NAVY),
        ("冷修占比", "30.81%", "占在产产能", RED),
        ("产线", "192 / 293", "在产 / 总条数", SLATE),
        ("库存天数", "54 → 45 天", "去库近两成", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "价格是怎么回来的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("2025 年底", "2.0mm 镀膜玻璃 11 元/平方米。"),
        ("2026.6—7", "跌到 8.5 元，跌破多数企业现金成本。"),
        ("8、9、11 月", "三次上调，回到 11.5 元，年内新高。"),
        ("驱动", "不是需求，是供给收缩。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.185, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_冷修的三分之一")


def fig2():
    fig, ax = page(
        "两轮减产",
        "从被迫止损到主动控产",
        source="来源：玻璃工业网 2026-09-07。",
        punch="减产只有在“退不回来”的时候才算数。",
        foot="说明：头部企业仍有约 8,000 吨已建成可随时点火产线。")

    columns(ax, [
        ("第一轮", RED, "5—6 月",
         "价格跌破\n现金成本线。\n\n库存冲高，\n中小企业\n现金流失血。\n\n龙头企业\n优先保份额。",
         "性质", "被迫止损，\n执行参差。"),
        ("第二轮", NAVY, "8 月",
         "头部、中型企业\n提前启动冷修、\n控产。\n\n从“亏了处置”\n变成“亏前干预”。\n\n主动控产。",
         "性质", "风险前置，\n但非行业共识。"),
        ("隐忧", TEAL, "复产",
         "头部手里还有\n约 8,000 吨\n可随时点火产线。\n\n价格一回到\n现金成本以上，\n这批就会回来。",
         "结果", "涨价的天花板\n是复产速度。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图2_两轮减产")


def fig3():
    fig, ax = page(
        "需求端其实更差",
        "涨价不是需求拉动",
        source="来源：卓创资讯、行业统计 2026。",
        punch="价格是报出去了，下游并不买账。",
        foot="说明：装机数据为 2026 年 1—9 月累计，同比口径。")

    vbars(ax, [
        ("新增装机\n同比", -53.9, GRAY),
        ("组件价格\n（元/瓦×10）", 7.0, NAVY),
        ("头部现金成本\n（元/㎡）", 9.0, TEAL),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=60.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "三重利空：组件亏损、单位用量下降、没有抢装", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "电池功率提升，同样装机容量所需玻璃面积在减少。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_需求端")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
