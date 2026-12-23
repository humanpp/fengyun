# -*- coding: utf-8 -*-
"""《刚果金又把钴出口停了，钴价一天反跌1万8》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "禁令重申当天，钴系报价全线回落",
        source="来源：长江有色金属网（2026-12-16）、上海钢联（2026-12-14 数据）。",
        punch="出口停了，价格反而跌了。",
        foot="说明：报价为国内现货含税均价。")

    kpi_row(ax, [
        ("1#钴现货", "30万元/吨", "一天跌 1.8 万元", RED),
        ("钴粉", "42.5万元/吨", "一天跌 1.75 万元", NAVY),
        ("电池级硫酸钴", "7.45万元/吨", "一天跌 1,000 元", TEAL),
        ("三元前驱体", "-7.12%", "11 月产量环比", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么禁令托不住价格", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("矿端", "刚果金全球约七成产量，11 月 30 日起再次暂停出口"),
        ("中间品", "硫酸钴、氯化钴、氧化钴同步走弱，越靠矿端跌越狠"),
        ("需求", "消费电子出货平淡，电芯厂维持低库存、按需采购"),
        ("替代", "三元被铁锂挤，11 月三元前驱体产量环比降 7.12%"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.152, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "一天跌多少",
        "12 月 16 日钴系报价单日跌幅",
        source="来源：长江有色金属网（2026-12-16）。",
        punch="从矿端到中间品，一天全线回落。",
        foot="说明：单位元/吨，为当日现货均价较前一交易日变动。")

    vbars(ax, [
        ("1#钴\n（元/吨）", 18000, RED),
        ("钴粉\n（元/吨）", 17500, NAVY),
        ("氧化钴\n（元/吨）", 5000, SLATE),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.140, gap=0.105,
        scale=20000.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "禁令重申当天，1#钴一天跌掉 1.8 万元、钴粉跌 1.75 万元", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "越靠近矿端的品种跌得越狠，说明市场交易的是供应没那么紧。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_一天跌多少")


def fig3():
    fig, ax = page(
        "三层账",
        "禁令为什么传不下去",
        source="来源：公开报道与行业资料整理。",
        punch="上游惹不起，下游说不动，中间最难受。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("矿端", NAVY, "刚果金七成",
         "全球约七成\n\n钴矿产自刚\n\n果金。11 月\n\n30 日起再次\n\n暂停出口，\n\n推本土加工。\n",
         "政策", "限得住新矿\n限不住库存。"),
        ("冶炼与回收", RED, "两头受挤",
         "高价买矿，\n\n低价卖硫酸\n\n钴。回收料\n\n不在禁令里，\n\n价格高就冒\n\n出来压价。\n",
         "缓冲", "价格越高\n回收越多。"),
        ("下游", TEAL, "需求在缩",
         "三元被铁锂\n\n挤，前驱体\n\n产量降 7%。\n\n手机平板出\n\n货平淡，电\n\n芯按需采购。\n",
         "缩量", "不接高价\n不备库存。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
