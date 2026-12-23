# -*- coding: utf-8 -*-
"""《钠电正极只剩两条路：储能选聚阴离子，动力选层氧》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "三条路线，三年换位",
        "聚阴离子翻上来，层氧退下去",
        source="来源：三个皮匠报告 2026；高工钠电产业峰会。",
        punch="不是谁的技术更好，是谁找到了对的场景。",
        foot="说明：占比为出货量口径，2023 与 2026 年对比。")

    kpi_row(ax, [
        ("聚阴离子", "约 77%", "2023 年约 17%", RED),
        ("层状氧化物", "不足 20%", "2023 年约 62%", NAVY),
        ("普鲁士蓝", "被边缘化", "仍在小规模验证", GRAY),
        ("储能场景占比", "71%", "聚阴离子在储能内", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "三条路线的性格", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("层氧", "能量密度高（160—175Wh/kg），含镍 30% 以上，成本高。"),
        ("聚阴离子", "循环超 15,000 次，成本低，能量密度偏低。"),
        ("普鲁士蓝", "理论最便宜，结晶水与缺陷难解，进度落后。"),
        ("结论", "储能要寿命与成本，动力要能量密度。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.175, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_三条路线")


def fig2():
    fig, ax = page(
        "成本是硬边界",
        "NFPP 只要铁锂正极的四成价",
        source="来源：三个皮匠报告 2026（正极均价）；行业数据。",
        punch="钠电比铁锂贵六成，凭什么活？",
        foot="说明：均价为行业口径区间中值，含税口径。")

    vbars(ax, [
        ("NFPP 正极\n（千元/吨）", 25.65, NAVY),
        ("层状氧化物\n（千元/吨）", 49.25, RED),
    ], x0=0.180, base_y=0.385, max_h=0.275, width=0.150, gap=0.160,
        scale=60.0, label_size=8.2, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "NFPP 约为磷酸铁锂正极的 42%；层氧贵近一倍", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "钠电度电成本 0.65 元 vs 锂电 0.4 元；钠电芯 0.55—0.65，铁锂 0.36—0.41 元/Wh。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_成本对比")


def fig3():
    fig, ax = page(
        "规模决定成本",
        "不是永远贵，是还没跑到那个量",
        source="来源：高工钠电产业峰会 2026。",
        punch="先有量、再有成本，是制造业的老命题。",
        foot="说明：成本区间对应不同产能规模，非时间序列。")

    columns(ax, [
        ("百 MWh", GRAY, "0.60—0.85",
         "试产阶段。\n\n多数钠电产线\n现在还在这里\n或刚跨出来。\n\n成本高于铁锂\n一大截。",
         "状态", "不赚钱\n但必须做。"),
        ("GWh 级", NAVY, "0.45—0.65",
         "量产阶段。\n\n成本开始\n明显下移。\n\n产能利用率\n是核心变量。",
         "路径", "跑满产能\n就是降本。"),
        ("单线 3GWh", RED, "0.35 起",
         "规模上去后\n可低至\n0.35 元/Wh。\n\n与铁锂\n正面竞争\n的范围。",
         "判断", "钠电的\n盈亏分水岭。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_规模决定成本")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
