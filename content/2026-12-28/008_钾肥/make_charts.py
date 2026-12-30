# -*- coding: utf-8 -*-
"""《钾肥港口堆了515万吨，比去年多272万吨，价格还在跌》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "钾肥：库存、价格与开工",
        source="来源：行业公开资讯、隆众资讯（2026-12-26/28）。",
        punch="港口堆到历史高位，复合肥只开三成四。",
        foot="说明：为行业资讯机构统计口径，不同机构数值略有差异。")

    kpi_row(ax, [
        ("港口氯化钾库存", "515 万吨", "同比多 272 万吨", RED),
        ("62% 白钾报价", "2,550—2,850", "元/吨，进口货源", NAVY),
        ("硫酸钾 52% 粉", "3,350 元", "吨价创新低，仍未止跌", SLATE),
        ("复合肥开工率", "34.11%", "冬储预收慢、到货约 1 成", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么钾肥最弱：三股水一起流进港口", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("进口", "氯化钾持续到港，港口库存一路累到 515 万吨"),
        ("国产", "国产钾成本低、价格挺着，进口钾更难卖"),
        ("需求", "复合肥开工 34%，经销商随用随采、不敢囤货"),
        ("中期", "老挝第三斜井投运，氯化钾产能 300 万吨/年"),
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
        "库存对比",
        "港口氯化钾库存（万吨）",
        source="来源：行业公开资讯（2026-12）。",
        punch="一年多了 272 万吨，库存翻了一倍多。",
        foot="说明：去年数值按「今年 515 万吨、同比多 272 万吨」倒算，约 243 万吨。")

    vbars(ax, [
        ("去年同期", 243, SLATE),
        ("2026 年 12 月", 515, RED),
    ], x0=0.230, base_y=0.385, max_h=0.275, width=0.210, gap=0.180,
        scale=600.0, label_size=8.6, value_size=11.0, unit=" 万吨")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "库存翻倍，价格难涨：成本锚只能延缓下跌，扭转不了方向",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "2025 年氯化钾进口大合同价 355 美元/吨，折算成本约 2,400—2,600 元/吨。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_库存对比")


def fig3():
    fig, ax = page(
        "三层账",
        "钾肥这条链：进口、国产、复合肥",
        source="来源：行业公开资讯（2026-12-26/28）。",
        punch="成本底不是价格底。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("进口", NAVY, "港口堆货",
         "氯化钾进口持续\n到港；\n港口库存超\n515 万吨；\n62% 白钾\n2,550—2,850\n元/吨；\n贸易商回笼\n资金压力大。",
         "状态", "高库存压制"),
        ("国产", RED, "盐湖挺价",
         "青海、新疆\n盐湖产钾；\n成本低、有\n资源属性；\n国产钾挺价，\n进口钾更难\n卖；硫酸钾\n加工费被挤没。",
         "状态", "挺价但难涨"),
        ("下游", TEAL, "复合肥",
         "复合肥开工\n34.11%；\n冬储预收\n4—7 成、到货\n仅 1 成；\n经销商随用\n随采；\n农户按需买肥。",
         "状态", "需求不接"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
