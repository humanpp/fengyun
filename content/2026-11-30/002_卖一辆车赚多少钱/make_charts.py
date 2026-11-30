# -*- coding: utf-8 -*-
"""
《卖一辆 15 万的车，能赚多少钱》配套图表

事实口径（崔东树统计，经钛媒体 2026-11-30 报道）：
  · 1—10 月汽车行业利润率 3.2%；收入 +1.9%；成本 +3.2%；利润 -26%。
  · 电池占整车成本三到四成；2026 年碳酸锂价格大幅回落。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "收入涨 1.9%，利润掉 26%",
        "同一年里，三个方向不同的数字",
        source="来源：崔东树统计，经钛媒体 2026-11-30 报道。为行业整体口径。",
        punch="收入涨得比成本慢，利润就会掉得比收入多得多。",
        foot="事实来源：1—10 月利润率 3.2%、收入 +1.9%、成本 +3.2%、利润 -26%。")

    rows = [
        ("收入", "+1.9%", TEAL, "卖出去的钱，小幅增长"),
        ("成本", "+3.2%", SLATE, "造车的钱，涨得更快"),
        ("利润", "-26%", RED, "最后剩下的，少了一大截"),
    ]
    y = 0.660
    for name, val, color, note in rows:
        card(ax, 0.045, y - 0.105, 0.900, 0.120, color, lw=1.2)
        ax.text(0.070, y - 0.045, name, fontsize=8.6, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.200, y - 0.045, val, fontsize=20.0, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.430, y - 0.045, note, fontsize=7.6, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.140

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "低利润率下，成本每变动 1 个百分点，对利润的影响会被放大几十倍。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图1_三个增速")


def fig2():
    fig, ax = page(
        "一辆 15 万元的车，对应约 4,800 元利润",
        "按行业平均利润率 3.2% 测算",
        source="说明：本图为按行业平均利润率所作的示意性测算，非具体车型数据。",
        punch="一次召回、一次降价，就可能把这 4,800 元吃掉。",
        foot="说明：测算仅用「售价 × 行业利润率」，未考虑车型结构、区域与渠道差异。")

    card(ax, 0.045, 0.470, 0.400, 0.200, NAVY, lw=1.3)
    ax.text(0.070, 0.628, "车价", fontsize=8.4, color=NAVY, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.565, "15 万元", fontsize=24.0, color=NAVY, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.505, "主流家用车价格带", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.545, 0.470, 0.400, 0.200, RED, lw=1.3)
    ax.text(0.570, 0.628, "对应利润（3.2%）", fontsize=8.4, color=RED, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.565, "约 4,800 元", fontsize=22.0, color=RED, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.505, "约一台中端手机的价钱", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.045, 0.300, 0.900, 0.135, LIGHT, face="white")
    ax.text(0.068, 0.400, "这 4,800 元要覆盖什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.358, "研发（一款新车几十亿）、采购（上千个零部件）、生产、物流、渠道、售后。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.322, "薄到几乎没有容错空间——一次涨价或召回，就可能归零。",
            fontsize=7.8, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图2_一辆车的利润")


def fig3():
    fig, ax = page(
        "以价换量，代价在别处",
        "买到便宜的当下，和更贵的以后",
        source="来源：基于公开信息的产业分析。",
        punch="便宜的当下，和更贵的以后，往往是同一件事的两面。",
        foot="说明：本图为影响面的定性分析，不构成对任何企业产品质量的评价。")

    flow(ax, [
        ("降价抢份额", "价格战\n收入增长慢", GRAY),
        ("成本难降", "配置升级\n电池与渠道", SLATE),
        ("利润变薄", "3.2%\n容错空间小", RED),
        ("代价后置", "材料与测试\n售后投入", NAVY),
    ], y=0.590, x0=0.045, w=0.200, h=0.140, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "对买车的人，两句话", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("实惠是真的", "同样 15 万，现在的车比五年前强太多，这一点不用怀疑。"),
        ("余量在变小", "利润薄到 3.2%，材料、工艺、测试的投入会被压缩。"),
        ("售后看长期", "经销商利润薄，关店就多；三包与召回的意愿也会弱。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_以价换量的代价")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
