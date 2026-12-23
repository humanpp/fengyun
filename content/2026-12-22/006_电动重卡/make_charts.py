# -*- coding: utf-8 -*-
"""《电动重卡月销5.53万辆，渗透率68.85%：电池新去处》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "新能源重卡：最陡的一段爬坡",
        source="来源：第一商用车网（转引自东吴证券 2026-12-21）、动力电池联盟。",
        punch="一台重卡带电量，顶八台家用车。",
        foot="说明：渗透率为新能源重卡终端渗透率，销量为终端口径。")

    kpi_row(ax, [
        ("11月新能源重卡", "5.53万辆", "同比 +98%", RED),
        ("11月渗透率", "68.85%", "创历史新高", NAVY),
        ("1—11月累计", "31.69万辆", "同比 +71%", TEAL),
        ("11月动力电池装车", "123.3GWh", "同比 +31.8%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么重卡能跑这么快", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("算得清", "路线固定、里程长，油费换成电费，两三年省回差价"),
        ("带得多", "一辆重卡带 400—600 度电，一个月约吃掉 28GWh"),
        ("换得快", "车电分离，几分钟换一块满电电池，不耽误拉货"),
        ("有卡点", "大功率充电桩、换电站密度、电池衰减与残值"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.130, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "渗透率",
        "新能源重卡的渗透进展",
        source="来源：第一商用车网（转引自东吴证券 2026-12-21）。",
        punch="1—11 月 43.05%，11 月 68.85%。",
        foot="说明：单位 %，新能源重卡占重卡终端销量比例。")

    vbars(ax, [
        ("1—11月累计\n（%）", 43.05, SLATE),
        ("11月单月\n（%）", 68.85, RED),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.160, gap=0.170,
        scale=80.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "1—11 月渗透率 43.05%，11 月单月 68.85%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "11 月销量 5.53 万辆，同比 +98%、环比 +56%；1—11 月累计 31.69 万辆。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_渗透率")


def fig3():
    fig, ax = page(
        "三层账",
        "重卡电动化谁受益",
        source="来源：公开报道与行业数据整理。",
        punch="重卡停不起，所以换电比充电更受欢迎。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("重卡与运力", NAVY, "算的是每公里",
         "路线固定、里程\n长；柴油换成\n低谷电或换电，\n油电差价两三\n年回本。一台\n车带 400 到\n600 度电。",
         "加速", "生产资料，\n账本说话。"),
        ("电池", RED, "大电芯与换电",
         "11 月动储电池\n销量 261.5GWh。\n一辆重卡带\n500 度电，月\n销 5.53 万辆\n约 28GWh。磷\n酸铁锂占 88.2%。",
         "增量", "电池变成可\n租可换的资\n产。"),
        ("补能网络", TEAL, "决定能开多远",
         "大功率充电桩\n对变压器、电\n网接入要求高；\n换电站要成网\n才好用；电池\n衰减与残值待\n定。",
         "卡点", "桩和站铺到\n哪，车开到\n哪。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
