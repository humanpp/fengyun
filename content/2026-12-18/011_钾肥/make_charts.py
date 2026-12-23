# -*- coding: utf-8 -*-
"""《中国钾肥大合同 348 美元，港口却堆着 460 万吨》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "签了高价合同，堆了历史新高",
        "2026 年钾肥的四个数",
        source="来源：三个皮匠报告（2026）、隆众资讯（2026-11）。",
        punch="能压价格，但要吞库存；有库存，才敢压价格。",
        foot="说明：库存含国储，现货为不同时点报价。")

    kpi_row(ax, [
        ("大合同价", "348 美元/吨", "2025 年 11 月锁定", NAVY),
        ("港口库存", "463.18 万吨", "10 月中旬，历史新高", RED),
        ("1—9 月进口", "1,279.79 万吨", "同比 +47.64%", TEAL),
        ("11 月现货", "2,696 元/吨", "62% 白钾月均", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "库存为什么去掉不了", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("结构", "约 300 万吨为国储，自由流通仅 180—200 万吨"),
        ("倒挂", "大合同折人民币约 2,850—2,900 元，现货 2,696 元"),
        ("依存", "年需求约 1,900 万吨，进口依存度接近 70%"),
        ("分化", "盐湖前三季利润 +11%，亚钾营收 +41.5%，贸易商亏损"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "港口氯化钾库存",
        "两个月，从 452 万吨到 485 万吨",
        source="来源：三个皮匠报告（2026）、隆众资讯（2026-11）。",
        punch="同比多出 260 万吨，等于多了半年的进口量。",
        foot="说明：11 月初为 480—490 万吨区间中值；库存含国储。")

    vbars(ax, [
        ("10 月第三周\n（万吨）", 452.3, SLATE),
        ("10 月中旬\n（万吨）", 463.2, NAVY),
        ("11 月初\n（万吨）", 485, RED),
    ], x0=0.115, base_y=0.385, max_h=0.275, width=0.135, gap=0.110,
        scale=520.0, label_size=7.8, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "同比多出 254—262 万吨；其中约 300 万吨为国家储备", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位为万吨，为港口氯化钾库存口径；柱高按 520 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_进口与库存")


def fig3():
    fig, ax = page(
        "三种角色",
        "谁掌握资源，谁拿走利润",
        source="来源：公开资料整理。",
        punch="同一个行业，两种命运。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("矿端", NAVY, "成本极低",
         "盐湖前三季\n\n钾肥营收 84.09 亿\n\n利润总额 49.93 亿。\n\n藏格上半年\n毛利率 65.19%。\n\n亚钾营收 +41.5%，\n\n均价约 2,930 元。",
         "底气", "有矿就有\n成本优势。"),
        ("贸易商", RED, "没有资源",
         "大合同 348 美元\n\n折人民币约 2,850。\n\n现货跌到 2,696，\n\n部分品种\n跌破进口成本。\n\n库存高位，\n\n越卖越亏。",
         "处境", "低买高卖，\n最先挨打。"),
        ("加工厂", TEAL, "买钾再加工",
         "曼海姆硫酸钾\n\n开工率 29.63%，\n\n资源型却有\n93.48%。\n\n买氯化钾再加工，\n\n原料被别人\n\n拿着。",
         "结论", "加工型\n只能等。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三种角色")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
