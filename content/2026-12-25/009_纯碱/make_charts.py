# -*- coding: utf-8 -*-
"""《纯碱一吨亏177元，库存137万吨还降不下来》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "纯碱：亏着、堆着、还产着",
        source="来源：第一创业期货纯碱玻璃日报（2026-12-24/25）、隆众资讯。",
        punch="成本托着底，库存压着顶。",
        foot="说明：毛利为机构测算口径，不同工艺与区域差异较大。")

    kpi_row(ax, [
        ("氨碱（重碱）", "-177 元/吨", "华北，每吨毛利", RED),
        ("联碱（重碱）", "-51.5 元/吨", "华东，靠氯化铵补贴", SLATE),
        ("厂家库存", "137.05 万吨", "周环比 +1.09 万吨", NAVY),
        ("周开工率", "77.82%", "环比 -2.56 个百分点", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么亏着还要产", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("供应", "周产 70.48 万吨、环比减 2.32 万吨；开工 77.82%"),
        ("需求", "浮法玻璃日熔 13.73 万吨 + 光伏玻璃 6.687 万吨 = 20.42 万吨/日"),
        ("成本", "华北氨碱成本 1,227 元/吨、华东联碱成本 1,847 元/吨"),
        ("复产", "江苏个别停车企业存 2027 年 1 月重启预期，检修不是退出"),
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
        "需求账",
        "纯碱两下游的日熔量（万吨/日）",
        source="来源：第一创业期货（2026-12-25）。",
        punch="玻璃一冷修，重碱的订单就熄火。",
        foot="说明：日熔量为行业样本口径，仅指浮法与光伏玻璃。")

    vbars(ax, [
        ("浮法玻璃", 13.73, NAVY),
        ("光伏玻璃", 6.687, TEAL),
    ], x0=0.210, base_y=0.385, max_h=0.275, width=0.240, gap=0.190,
        scale=16.0, label_size=9.4, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "玻璃三种燃料全在亏：煤制 -144.62、石油焦 -182.55、天然气 -160.6 元/吨",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "11 月重碱消费 116.95 万吨、环比减 5.33 万吨；纯碱产销率 98.45%、环比 -11.56 个百分点。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_需求账")


def fig3():
    fig, ax = page(
        "三层账",
        "纯碱、玻璃、天然碱：谁在扛",
        source="来源：第一创业期货、隆众资讯、51 化工网（2026-12）。",
        punch="检修不是退出，产能还在那儿。",
        foot="说明：为产业链分工描述，不指向具体企业。")

    columns(ax, [
        ("纯碱厂", NAVY, "在亏",
         "华北氨碱重碱\n-177 元/吨、华东\n联碱重碱 -51.5\n元/吨；氨碱成\n本 1,227 元、联\n碱成本 1,847 元\n/吨；联碱靠氯\n化铵高位补贴；\n开工率 77.82%。",
         "工艺差", "氨碱硬扛，\n联碱靠搭头。"),
        ("玻璃厂", RED, "在冷修",
         "浮法日熔 13.73\n万吨、光伏日熔\n6.687 万吨；三\n种燃料路线全\n亏 144—183 元\n/吨；11 月重碱\n消费环比减\n5.33 万吨；日\n熔降，纯碱刚\n需就降。",
         "需求收缩", "玻璃熄火，\n纯碱跟着冷。"),
        ("长期供给", TEAL, "天然碱",
         "天然碱从碱湖提\n取，成本远低于\n氨碱与联碱；大\n型天然碱项目推\n进、产能投放节\n奏明确；价格跌\n到 1,000 元，天\n然碱还有利润，\n氨碱已在亏损。",
         "成本曲线", "边际产能退不\n干净，价格起\n不来。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
