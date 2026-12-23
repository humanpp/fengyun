# -*- coding: utf-8 -*-
"""《碳酸锂站上9万：津巴布韦明年只让出口硫酸锂》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "碳酸锂：价格反弹，供需两头都没热",
        source="来源：同花顺财经（2026-12-21）、上海钢联（2026-12-14）。",
        punch="推着价格走的是预期，不是需求。",
        foot="说明：现货为国内主流市场含税均价，单位元/吨。")

    kpi_row(ax, [
        ("电碳现货", "9.085万", "12-21 单日 +2,750 元", RED),
        ("周产量", "-1,070吨", "连续第二周回落", NAVY),
        ("社会库存", "5.41万吨", "环比 -1,070 吨", TEAL),
        ("外购矿利润", "-1,022元", "每吨仍亏，亏损收窄", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么供给一缩，价格就起来", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("海外", "津巴布韦配额年底到期，2027 年 1 月起只许出口硫酸锂"),
        ("国内", "盐湖季节性减产、辉石冶炼亏损降负荷，周产连降两周"),
        ("库存", "样本库存、社会库存、期货仓单三组数一起往下走"),
        ("需求", "铁锂周产、六氟月产在降，下游低库存按需点价"),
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
        "价格路径",
        "电池级碳酸锂现货，12 月",
        source="来源：上海钢联（2026-12-14）、同花顺财经（2026-12-21）。",
        punch="不到两周，从 8.5 万回到 9 万上方。",
        foot="说明：单位万元/吨，含税均价。")

    vbars(ax, [
        ("12-11\n（万元/吨）", 8.53, SLATE),
        ("12-14\n（万元/吨）", 8.85, NAVY),
        ("12-18\n（万元/吨）", 8.85, NAVY),
        ("12-21\n（万元/吨）", 9.085, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.115, gap=0.085,
        scale=10.0, label_size=7.6, value_size=10.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "12 月 11 日 8.53 万，12 月 21 日 9.085 万，站上 9 万", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "12 月 14 日单日上调 1,650 元，12 月 21 日单日上调 2,750 元。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_价格路径")


def fig3():
    fig, ax = page(
        "三层账",
        "这轮反弹谁在推",
        source="来源：公开报道与机构数据整理。",
        punch="短紧长松，是现在这条曲线给的答案。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("海外资源国", NAVY, "改出口规则",
         "津巴布韦配额\n年底到期，明\n年 1 月起只\n许出口硫酸锂；\n当地硫酸锂产\n能要等下半年\n集中投产。",
         "时间差", "政策先落地，\n产能后到位。"),
        ("国内供给", RED, "被动减产",
         "盐湖冬季减产，\n辉石冶炼亏损\n降负荷。周产\n环比 -1,070\n吨；外购辉石\n每吨仍亏一千\n多元。",
         "收缩", "供给一缩，\n库存往下掉。"),
        ("需求端", TEAL, "并不旺",
         "铁锂周产 -3,803\n吨，六氟月产\n-1,080 吨。\n正极厂维持低\n库存，按需点\n价，不敢囤。",
         "偏冷", "终端车卖得\n动，材料厂\n不敢买。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
