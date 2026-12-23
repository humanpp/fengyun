# -*- coding: utf-8 -*-
"""《铜价9.75万一吨，仓库里的铜一周多了三成》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "铜：价格在涨，库存也在涨",
        source="来源：长江有色金属网（2026-12-21）、国海良时（2026-12-21）。",
        punch="缺的是矿，不是铜。",
        foot="说明：价格为含税现货，库存为交易所口径。")

    kpi_row(ax, [
        ("1#铜现货", "9.75万元", "12-21 单日 +1,410", RED),
        ("铜精矿加工费", "-188美元", "每干吨，冶炼倒贴", NAVY),
        ("冶炼利润", "-2,600元", "每吨", TEAL),
        ("上期所铜库存", "4.01万吨", "一周 +1.01 万吨", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么价格和库存一起涨", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("矿端", "加工费负 188 美元，冶炼倒贴抢矿"),
        ("冶炼", "每吨亏 2,600 元，靠硫酸等副产品补贴"),
        ("库存", "上期所一周增 33%，伦敦金属交易所 34 万吨高位"),
        ("需求", "铜杆成交周环比 -4.1%，电缆、地产、家电都弱"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.126, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "库存对比",
        "两大交易所的精炼铜库存",
        source="来源：国海良时期货研究所、同花顺财经（2026-12-21）。",
        punch="一周多了 1 万吨，涨幅三成多。",
        foot="说明：单位万吨，交易所口径，不含社会库存。")

    vbars(ax, [
        ("上期所铜库存\n（万吨）", 4.01, RED),
        ("伦敦金属交易所\n（万吨）", 34.17, NAVY),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.160, gap=0.170,
        scale=36.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "上期所铜库存 40,060 吨，一周增加 10,057 吨；伦交所 341,700 吨", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "现货升水 2,950 元还拿得到货，但下游成交并未放量。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_库存对比")


def fig3():
    fig, ax = page(
        "三层账",
        "铜这条链谁在赚钱",
        source="来源：公开报道与机构数据整理。",
        punch="矿端吃肉，冶炼喝汤，加工啃骨头。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("矿端", NAVY, "最赚钱",
         "铜精矿紧，加\n工费被压到负\n188 美元。矿\n端拿走超额利\n润。刚果金\n2026 年铜产\n量或超 380\n万吨。",
         "吃肉", "越靠上游，\n越有定价权。"),
        ("冶炼", RED, "最难受",
         "每吨精铜亏\n2,600 元，靠\n硫酸、金银等\n副产品补贴。\n高炉停不得，\n越抢矿越亏。",
         "喝汤", "停比亏更\n难受。"),
        ("加工与终端", TEAL, "两头挤",
         "铜杆按铜价加\n加工费报价，\n铜价涨、加工\n费薄；电缆、\n空调、地产订\n单不旺。",
         "啃骨头", "成本上去，\n售价上不去。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
