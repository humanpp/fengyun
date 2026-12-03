# -*- coding: utf-8 -*-
"""《前 11 个月，二手房成交涨了 11.7%》配套图表

事实口径（陆家嘴财经早餐 2026-12-03 引述）：
  · 前 11 个月二手房交易网签面积 74689 万㎡，同比 +11.7%。
  · 中指研究院：11 月 18 城二手住宅成交 12.7 万套，同比 +17%。
  · 克而瑞：11 月重点 20 城二手房成交面积同比 +18.1%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "三个来源，一个方向",
        "二手房成交量在回升",
        source="来源：陆家嘴财经早餐 2026-12-03 引述。为网签口径，非价格。",
        punch="成交量上涨，不等于价格上涨。",
        foot="事实来源：前 11 个月 74689 万㎡（+11.7%）；18 城 12.7 万套（+17%）；"
             "20 城成交面积（+18.1%）。")

    kpi_row(ax, [
        ("前 11 个月网签", "7.47 亿㎡", "同比 +11.7%", NAVY),
        ("11 月 18 城", "12.7 万套", "同比 +17%", TEAL),
        ("11 月 20 城", "+18.1%", "成交面积同比", RED),
    ], x0=0.045, y=0.575, w_each=0.283, h=0.145, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.190, LIGHT, face="white")
    ax.text(0.068, 0.462, "三个词，别混用", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.442, 0.442], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.402, "挂牌量＝想卖的有多少；成交量＝真正成交的有多少；网签面积＝系统里完成备案的面积。",
            fontsize=7.4, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.360, "只有成交（网签）是真实发生的交易，挂牌量只代表「意愿」。",
            fontsize=7.6, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_三个数字")


def fig2():
    fig, ax = page(
        "为什么二手比新房活跃",
        "三个原因，两个是结构性的",
        source="来源：基于公开信息的结构分析。",
        punch="需求还在，只是更谨慎、更看重确定性。",
        foot="说明：本图为原因分析，不含具体城市的成交数据。")

    flow(ax, [
        ("交付确定", "现房看得见\n不用等一两年", NAVY),
        ("选择更宽", "老城区、成熟配套\n学校医院都是现成的", TEAL),
        ("价格可谈", "业主分散定价\n更容易反映真实供需", SLATE),
    ], y=0.590, x0=0.045, w=0.260, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "「量」和「价」必须分开看", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.412, "业主普遍让价，成交量会上去，价格可能还在往下走——这叫「以价换量」。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "成交量萎缩但价格坚挺，说明卖方不着急、买方在观望。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "只看其中一个，结论一定会偏。",
            fontsize=7.8, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图2_为什么二手更活跃")


def fig3():
    fig, ax = page(
        "这个数据反映了什么",
        "流动性比价格更重要",
        source="来源：基于公开数据的分析。",
        punch="没有流动性的市场，价格是没有意义的数字。",
        foot="说明：本图为数据含义的分析，不涉及房价走势判断。")

    rows = [
        ("需求真实存在", "11.7% 的增长说明有大量家庭在买房换房，不是「没人买」。", NAVY),
        ("向确定性倾斜", "现房、成熟配套、可谈价格，这三点的吸引力在上升。", TEAL),
        ("市场在流动", "有人买有人卖有人换，流动性在恢复。", SLATE),
        ("区域差异大", "全国数据是平均数，同城不同区域都可能相反。", RED),
    ]
    y = 0.700
    for name, note, color in rows:
        card(ax, 0.045, y - 0.084, 0.900, 0.094, color, lw=1.1)
        ax.text(0.070, y - 0.040, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.220, y - 0.040, note, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.116

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "用全国数据判断本地市场，是最容易出错的做法。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_反映了什么")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
