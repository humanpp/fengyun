# -*- coding: utf-8 -*-
"""《多晶硅卖36元亏6块6：库存堆到70万吨，炉子还不能停》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "多晶硅：售价、成本、库存",
        source="来源：上海钢联（2026-12-14 至 12-18）、王志超（2026-12-18）。",
        punch="产一公斤，亏一公斤，仓库还压着几十万吨。",
        foot="说明：价格为含税报价，成本为行业测算口径。")

    kpi_row(ax, [
        ("N型料售价", "36元/kg", "成交偏向 32—34 元", RED),
        ("生产成本", "42.6元/kg", "每公斤亏 6.6 元", NAVY),
        ("行业库存", "70万吨", "社会库存 40.07 万吨", TEAL),
        ("12月产量", "8.1万吨", "11 月开工率 32.46%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "三个数是怎么咬在一起的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("价", "12 月窄幅偏弱、明稳暗降，成交 32—34 元/千克"),
        ("本", "12 月 N 型料成本 42.6 元/千克，高于市价 6.6 元"),
        ("库", "社库从 30.58 万吨升到 40.07 万吨，一年多三成"),
        ("需", "2026 年国内装机预计 153.69GW，同比降约 51%"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.110, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "卖一公斤亏多少",
        "售价与成本倒挂",
        source="来源：上海钢联（2026-12-14 至 12-18）、王志超（2026-12-18）。",
        punch="按 36 元卖，一吨亏 6600 元。",
        foot="说明：单位元/千克，致密料取成交区间，成本为行业测算口径。")

    vbars(ax, [
        ("生产成本\n（元/kg）", 42.6, SLATE),
        ("N型复投料\n（元/kg）", 35.0, NAVY),
        ("N型致密料\n（元/kg）", 33.0, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.140, gap=0.105,
        scale=45.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "每一根柱子都低于成本线，卖一公斤亏 7 到 10 块", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "成本 42.6 元，市价 33—36 元，价差就是全行业的亏损。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_卖一公斤亏多少")


def fig3():
    fig, ax = page(
        "三层账",
        "整条链谁在亏",
        source="来源：上海钢联（2026-12）、公开报道整理。",
        punch="四个环节，三个在亏。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("多晶硅", NAVY, "亏 6.6 元/kg",
         "成本 42.6 元，\n\n卖 36 元。\n\n炉子不能停，\n\n停一次损一\n\n次寿。库存\n\n70 万吨压着。\n",
         "亏现金", "谁都不愿\n先停炉。"),
        ("硅片", RED, "每片亏两毛八",
         "210R 均价\n\n0.896 元。\n\n成本 1.177\n\n元。排产约\n\n52.47GW，\n\n开工五成。\n",
         "亏利润", "减产技改\n等订单。"),
        ("组件电站", TEAL, "薄到忽略",
         "组件均价\n\n0.702 元/瓦。\n\n净利两三分。\n\n国内装机腰\n\n斩，海外淡\n\n季压价。\n",
         "勉强", "电站便宜\n是亏出来。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
