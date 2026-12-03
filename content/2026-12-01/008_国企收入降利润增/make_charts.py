# -*- coding: utf-8 -*-
"""
《国企收入少了 3.2%，利润却多了 1.3%》配套图表

事实口径（财政部数据，经陆家嘴财经早餐 2026-12-01 引述）：
  · 1—10 月国有企业营业总收入 66.61 万亿元，同比 -3.2%。
  · 利润总额 3.5 万亿元，同比 +1.3%。
  · 10 月末资产负债率 65.6%，同比 +0.4 个百分点。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "收入降，利润涨",
        "一个不常出现的组合",
        source="来源：财政部数据，经陆家嘴财经早餐 2026-12-01 引述。"
               "为全国国企汇总口径。",
        punch="判断的关键，不在总量，在结构。",
        foot="事实来源：营业收入 66.61 万亿元（-3.2%）；利润总额 3.5 万亿元（+1.3%）；"
             "资产负债率 65.6%（+0.4 个百分点）。")

    card(ax, 0.045, 0.470, 0.400, 0.200, RED, lw=1.3)
    ax.text(0.070, 0.628, "营业总收入", fontsize=8.4, color=RED, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.565, "-3.2%", fontsize=28.0, color=RED, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.505, "66.61 万亿元", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.545, 0.470, 0.400, 0.200, TEAL, lw=1.3)
    ax.text(0.570, 0.628, "利润总额", fontsize=8.4, color=TEAL, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.565, "+1.3%", fontsize=28.0, color=TEAL, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.505, "3.5 万亿元", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.045, 0.300, 0.900, 0.135, LIGHT, face="white")
    ax.text(0.068, 0.400, "还有一个数字：资产负债率 65.6%，同比 +0.4 个百分点", fontsize=8.4,
            color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.358, "利润在改善，杠杆也在上升——这个组合不能简单读成「变强了」。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图1_两个方向")


def fig2():
    fig, ax = page(
        "四种可能，数据没说是哪个",
        "同样是「收入降、利润增」，含义可能完全不同",
        source="来源：财务逻辑的分析框架，公开数据未细分至各项。",
        punch="如果利润主要来自非经营因素，可持续性就要打折扣。",
        foot="说明：本图为可能性列举，不构成归因认定。")

    rows = [
        ("成本降得更快", "收入降 3.2%，成本降 5%，利润反增。", NAVY),
        ("结构变化", "低毛利业务收缩，高毛利占比上升。", TEAL),
        ("非经营收益", "投资收益、资产处置、政府补助。", RED),
        ("基数效应", "上年计提大量减值，今年同比基数低。", SLATE),
    ]
    y = 0.700
    for name, note, color in rows:
        card(ax, 0.045, y - 0.092, 0.900, 0.102, color, lw=1.1)
        ax.text(0.070, y - 0.041, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.265, y - 0.041, note, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.112

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "考核导向从「做大营收」转向「提升效益」，某种程度上这是主动选择的结果。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_四种可能")


def fig3():
    fig, ax = page(
        "对普通人的三层影响",
        "就业、基建、价格",
        source="来源：基于公开数据的机制分析。",
        punch="对不同行业、不同企业，这个数据的含义差别很大。",
        foot="说明：本图为影响面的定性分析，不构成对具体企业的判断。")

    flow(ax, [
        ("就业", "业务规模收缩\n招聘与薪酬压力滞后体现", NAVY),
        ("基建与公共服务", "仍在加杠杆做事\n对地方经济是支撑", TEAL),
        ("价格", "上游降本维持利润\n下游成本压力缓解", SLATE),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "三个需要观察的问题", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("可持续性", "收入继续降，成本压缩空间会用尽，利润最终跟着下来。"),
        ("杠杆风险", "65.6% 整体可控，但结构上不同行业差异很大。"),
        ("利润质量", "非经营收益占比多少，是判断可持续性的关键。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_资产负债率上升")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
