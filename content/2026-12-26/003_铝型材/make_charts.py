# -*- coding: utf-8 -*-
"""《佛山铝型材两周跌1560元一吨，加工费只剩730元》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "佛山铝型材：价格、跌幅与加工费",
        source="来源：我的钢铁网（2026-12-24/25）。",
        punch="铝锭跌 420，型材跌 420，加工费被夹在中间。",
        foot="说明：佛山市场公开报价，不同牌号与订单量存在差异。")

    kpi_row(ax, [
        ("坚美喷涂料", "24,630 元", "12 月 25 日报价，元/吨", RED),
        ("两周跌幅", "1,560 元", "26,190 元 → 24,630 元", NAVY),
        ("佛山铝棒加工费", "730 元", "Φ90/100 报 19,350 元/吨", SLATE),
        ("广东 A00 铝锭", "18,620 元", "12 月 25 日，单日 -420 元", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "同一条链，四层报价", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("铝锭", "广东南储 A00 报 18,620 元/吨，一天跌 420 元；12 月单边下行"),
        ("铝棒", "Φ90/100 报 19,350 元/吨，加工费 730 元；Φ120 报 19,300 元，加工费 680 元"),
        ("型材", "坚美喷涂 24,630 元/吨；氧化 25,130；木纹 27,130（元/吨）"),
        ("价差", "型材买入铝棒加工：19,350 → 24,630，中间 5,280 元含挤压、表面处理与税"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "跌掉了多少加工费",
        "三个数字对比（元/吨）",
        source="来源：我的钢铁网（2026-12-24/25）。",
        punch="两周跌掉的 1,560 元，是铝棒加工费的 2 倍多。",
        foot="说明：加工费为佛山铝棒报价口径；型材跌幅为坚美喷涂料公开报价。")

    vbars(ax, [
        ("铝锭单日跌", 420, NAVY),
        ("铝棒加工费", 730, TEAL),
        ("型材两周跌", 1560, RED),
    ], x0=0.160, base_y=0.385, max_h=0.275, width=0.200, gap=0.140,
        scale=1560.0, label_size=8.6, value_size=11.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "12 月 11—23 日 26,190 元 → 12 月 24 日 25,050 元（-320）→ 12 月 25 日 24,630 元（-420）",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "同期广东 A00 铝锭 18,620 元/吨、单日 -420 元；铝棒加工费 730 元/吨。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_跌掉了多少加工费")


def fig3():
    fig, ax = page(
        "三层账",
        "铝锭、铝棒、型材：谁在跌、谁在挤",
        source="来源：我的钢铁网（2026-12-24/25）；海关数据。",
        punch="铝价是过手价，加工费才是自己的。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("铝锭", NAVY, "18,620 元",
         "广东南储 A00\n铝锭 18,620\n元/吨，单日\n跌 420 元；\n12 月 6063 白料\n由 19,000 跌至\n16,800 元/吨，\n跌幅 11.6%。",
         "跌 420 元", "累库、需求弱"),
        ("铝棒", RED, "加工费 730",
         "佛山 Φ90/100\n报 19,350 元/\n吨，加工费 730\n元；Φ120 报\n19,300 元，加\n工费 680 元；\n想提加工费，\n下游不接。",
         "想提提不动", "加工费被压"),
        ("型材", TEAL, "24,630 元",
         "坚美喷涂 24,630\n元/吨，氧化\n25,130，木纹\n27,130；两周\n跌 1,560 元；\n11 月铝型材\n出口 82,140 吨\n同比 +6.55%。",
         "两周跌 1560", "建筑弱、出口撑"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
