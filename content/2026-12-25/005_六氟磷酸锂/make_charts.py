# -*- coding: utf-8 -*-
"""《六氟磷酸锂从18万跌到6.9万，每吨亏3800元还在扩产》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "六氟磷酸锂：价格腰斩，产能还在",
        source="来源：生意社（2026-12-22/24）、同花顺财经（2026-12-24）、隆众资讯。",
        punch="卖一吨亏一吨，产能利用率只有一半。",
        foot="说明：利润为行业样本测算，价格区分基准价与市场价口径。")

    kpi_row(ax, [
        ("六氟磷酸锂价格", "6.9 万元/吨", "2025 年 12 月为 17.04 万元", RED),
        ("行业产能利用率", "51.7%", "近一半产能闲置", NAVY),
        ("样本吨亏损", "3,822.5 元", "生产一吨的利润", SLATE),
        ("电解液价格", "27,750 元/吨", "与上一交易日持平", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "一条链的四个价格，方向各不相同", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("原料", "碳酸锂 12 月 24 日报 91,100 元/吨，较 2025 年低点明显抬升"),
        ("六氟", "从 2025 年 12 月的 17.04 万元/吨跌到 6.9 万元，指数创历史新低"),
        ("下游", "储能型磷酸铁锂 41,750 元/吨（+200）、动力型 43,250 元/吨（+200）"),
        ("产能", "12 月产量 3.05 万吨、环比减 2,200 吨，但新项目仍在推进"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=6.9, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "一年跌六成",
        "六氟磷酸锂价格（元/吨）",
        source="来源：同花顺财经（2026-12-23）、生意社（2026-12-24）。",
        punch="从 17 万到 6.9 万，只用了不到一年。",
        foot="说明：2025 年 12 月为 170,370 元/吨，2026 年 12 月取生意社基准价 69,000 元/吨。")

    vbars(ax, [
        ("2025 年 12 月", 170370, NAVY),
        ("2026 年 12 月", 69000, RED),
    ], x0=0.210, base_y=0.385, max_h=0.275, width=0.240, gap=0.190,
        scale=190000.0, label_size=9.4, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "行业样本利润 -3,822.5 元/吨，产能利用率 51.7%；12 月产量 3.05 万吨、环比减 2,200 吨",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "同期碳酸锂报 91,100 元/吨、储能型磷酸铁锂 41,750 元/吨（+200）——原料与下游都在挺，中间在亏。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_一年跌六成")


def fig3():
    fig, ax = page(
        "三层账",
        "上游涨、中游亏、下游扩，钱卡在哪",
        source="来源：生意社、隆众资讯、同花顺财经、万华化学公告（2026-12）。",
        punch="减的是负荷，不减的是产能。",
        foot="说明：为产业链分工描述，不指向具体企业。")

    columns(ax, [
        ("上游锂盐", NAVY, "在涨",
         "电池级碳酸锂 12\n月 24 日报 91,100\n元/吨（-1,650），\n但较 2025 年低\n点明显抬升；锂\n价一涨，六氟的\n原料成本跟着\n往上走，加工费\n更难守住。",
         "成本", "原料涨，先压\n中游加工费。"),
        ("中游六氟", RED, "在亏",
         "价格 17.04 万 →\n6.9 万元/吨；样\n本利润 -3,822.5\n元/吨；产能利\n用率 51.7%；永\n太、天赐撤掉\n新建项目，改存\n量技改；磷化开\n泰、万华仍在扩。",
         "拧巴", "亏着也不停，\n等对手先退。"),
        ("下游电池", TEAL, "在扩",
         "储能型磷酸铁\n锂 41,750 元/吨\n（+200）；动力型\n43,250 元/吨\n（+200）；电解\n液 27,750 元/吨\n持平；储能电芯\n排产还在增长。",
         "需求", "需求在，但\n不愿多付钱。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
