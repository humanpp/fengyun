# -*- coding: utf-8 -*-
"""《硅料减产 19.5%，库存为什么反而更多》配套图表

事实口径（硅业分会 2026-12-03；TrendForce 2026-12-03；SOLARZOOM 2026-12-02）：
  · 11 月多晶硅 8.81 万吨、环比 -19.5%；12 月预计 8.5 万吨、-3.5%。
  · 库存 57 万吨以上，不降反增；在产企业 10 家。
  · 复投料 42—43 元/公斤；期货约 33 元/公斤。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "减产、累库、报价不动",
        "三件事同时发生在 2026 年 12 月初的硅料环节",
        source="来源：硅业分会 2026-12-03；TrendForce 2026-12-03；SOLARZOOM 2026-12-02。",
        punch="减产减的是增量，改变不了存量。",
        foot="说明：库存口径为行业多晶硅库存合计，不含在途与已签未交付部分。")

    kpi_row(ax, [
        ("11 月产量", "8.81万吨", "环比 -19.5%", NAVY),
        ("12 月预计", "8.5万吨", "环比 -3.5%", SLATE),
        ("行业库存", "57万吨+", "不降反增", RED),
    ], x0=0.045, y=0.590, w_each=0.270, h=0.150, gap=0.030)

    card(ax, 0.045, 0.320, 0.900, 0.195, LIGHT, face="white")
    ax.text(0.068, 0.482, "减产的幅度，在收窄", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.464, 0.464], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.424, "11 月减 19.5%，12 月只减 3.5%；在产企业仅 10 家，1 家复产、3 家减产。",
            fontsize=7.9, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "能减的已经减得差不多了——减产不是无成本的。",
            fontsize=7.9, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_减产与库存")


def fig2():
    fig, ax = page(
        "四个环节，一起僵住",
        "价格与库存：从硅料到组件",
        source="来源：TrendForce 2026-12-03；SOLARZOOM 2026-12-02；Mysteel 2026-11-27。",
        punch="硅料有价无市，组件每瓦亏三厘。",
        foot="说明：价格为 12 月初主流成交区间，代工模式占比高致实际成交低于报价。")

    columns(ax, [
        ("硅料", RED, "42—43 元/公斤",
         "· N 型复投料\n"
         "· 颗粒硅 40—41\n"
         "· 期货约 33 元",
         "库存", "57 万吨以上\n不降反增"),
        ("硅片", SLATE, "0.86 元/片",
         "· 183 尺寸\n"
         "· 210R 约 0.93\n"
         "· 210N 约 1.05",
         "库存", "约 28GW\n小幅上升"),
        ("电池", SLATE, "0.28 元/W",
         "· 183 与 210R 均 0.28\n"
         "· 210 约 0.29\n"
         "· 代工占比偏高",
         "库存", "约 8 天\n小幅上升"),
        ("组件", NAVY, "0.66—0.73 元/W",
         "· 头部 TOPCon 0.70—0.72\n"
         "· 二线约 0.68\n"
         "· 均价 0.713",
         "成本", "0.713 元/W\n每瓦亏 0.003 元"),
    ], y=0.350, h=0.400, x0=0.045, gap=0.025, w=0.209)

    save(fig, "图2_四个环节")


def fig3():
    fig, ax = page(
        "一个自我强化的循环",
        "减产为什么救不了价格",
        source="来源：硅业分会、TrendForce、SOLARZOOM 公开数据整理。",
        punch="减产从来不等于涨价，它只是让跌得慢一点。",
        foot="说明：本图为机制推演，非价格预测。")

    flow(ax, [
        ("减产 19.5%", "11 月净减\n2.1 万吨", RED),
        ("需求降得更快", "硅片电池排产\n同步回落", SLATE),
        ("库存反而增加", "57 万吨以上\n买方更有议价权", NAVY),
        ("报价与成交分家", "挂价撑着\n成交更少", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "为什么减产动不了价格", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("减增量", "减产降的是每月新增供给，不是 57 万吨存量。"),
        ("两头缩", "国内集中式收尾，海外窗口期结束，需求同时回落。"),
        ("看谁快", "采购量降得比产量快，市场上就还有卖不完的货。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.156, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_为什么没用")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
