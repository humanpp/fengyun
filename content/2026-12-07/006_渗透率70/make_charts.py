# -*- coding: utf-8 -*-
"""《新能源渗透率破 70%，因为油车掉得更快》配套图表

事实口径（乘联分会 2026-12-03 初步统计，11 月 1—30 日）：
  · 乘用车零售 169.3 万辆 -24%；新能源零售 118.9 万辆 -10%。
  · 新能源批发 185.1 万辆 +8%；零售与批发渗透率均 70.2%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "油车少卖 41 万，新能源少卖 13 万",
        "11 月乘用车零售：两年同期对比（万辆）",
        source="来源：乘联分会 2026-12-03 初步统计；去年同期按增速反推。",
        punch="分母缩得更快，占比就上去了。",
        foot="说明：去年数据为按同比增速反推的近似值。")

    hbars(ax, [
        ("新能源 2025-11", 132.1, GRAY),
        ("新能源 2026-11", 118.9, NAVY),
        ("油车 2025-11", 91.0, GRAY),
        ("油车 2026-11", 50.4, RED),
    ], x_right=0.790, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{:.1f} 万", label_size=8.4, value_size=9.2, scale=132.1)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "70.2% 是怎么来的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("油车", "从约 91 万掉到约 50 万，少卖 41 万辆。"),
        ("新能源", "从约 132 万掉到 119 万，少卖 13 万辆。"),
        ("结果", "占比从约 59% 升到 70.2%，是缩量里的份额提升。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_谁掉得多")


def fig2():
    fig, ax = page(
        "份额是这么升上去的",
        "油车退得多，新能源退得少",
        source="来源：乘联分会数据，按同比增速反推。",
        punch="渗透率上升 + 总量下降，是防守，不是增长。",
        foot="说明：去年同期数据为按增速反推的近似值。")

    flow(ax, [
        ("油车少 41 万", "从约 91 万\n掉到约 50 万", RED),
        ("新能源少 13 万", "从约 132 万\n掉到约 119 万", SLATE),
        ("分母缩更快", "总零售从约 223 万\n掉到 169 万", NAVY),
        ("渗透率 70.2%", "从约 59%\n升到 70.2%", TEAL),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "两个 70.2% 说明什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("零售 70.2%", "终端卖出去的车里，七成是新能源。"),
        ("批发 70.2%", "厂家发给渠道的车里，也是七成。"),
        ("两个一样", "说明渠道库存结构同步了，没有明显偏差。"),
        ("批发 -12% / 零售 -24%", "厂家出货掉得少，出口拉走了一部分。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.6, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.250, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_渗透率怎么来的")


def fig3():
    fig, ax = page(
        "谁在涨，谁在掉",
        "11 月的三种车企",
        source="来源：各车企公开交付数据，经同花顺 2026-12-07 汇总。",
        punch="海外多卖 6.5 万，抵掉国内少卖 6.3 万。",
        foot="说明：车企口径含出口，国内销量为扣除出口后估算。")

    columns(ax, [
        ("还在涨", NAVY, "头部集中",
         "· 比亚迪 49.3 万辆\n"
         "· 其中海外 17.2 万\n"
         "· 吉利新能源 22.1 万\n"
         "· 小米交付超 5 万\n"
         "· 埃安 4.1 万 +13.3%",
         "关键", "增量在海外\n国内靠份额\n不靠大盘"),
        ("在掉", RED, "同比腰斩",
         "· 问界 2.28 万辆\n"
         "· 同比 -55.94%\n"
         "· 环比 +3.00%\n"
         "· 燃油车整体 -24%\n"
         "· 合资压力更大",
         "关键", "止跌了\n但还没回来\n产品周期问题"),
        ("在补", TEAL, "出口抵平",
         "· 吉利国内少 6.34 万\n"
         "· 海外多 6.52 万\n"
         "· 一进一出正好抵平\n"
         "· 出口同比 +155%\n"
         "· 新能源出口占 75%",
         "关键", "总销量新高\n是国内退\n海外进"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三方账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
