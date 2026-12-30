# -*- coding: utf-8 -*-
"""《光伏玻璃跌到11元一平米，龙头亏8.36亿却去阿曼建厂》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "光伏玻璃 2026 年底：出清了一轮，还没反转",
        source="来源：硅业分会、隆众资讯、华夏时报（2026-12-29）。",
        punch="11 元/平米、开工 45%、龙头亏 8.36 亿。",
        foot="说明：价格为 2.0mm 口径；产能为行业调研值。")

    kpi_row(ax, [
        ("2.0mm 光伏玻璃均价", "11 元/平方米", "2024 年高点 18.25 元", RED),
        ("行业产能利用率", "49.64%", "开工率 45.21%", NAVY),
        ("福莱特前三季亏损", "8.36 亿元", "Q3 单季亏 4.73 亿元", SLATE),
        ("在产产能", "6.69 万吨/日", "停产产能约 6.9 万吨/日", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么亏着还在产：四件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("成本", "头部现金成本 8.5—9 元，二线 11—12 元，三线 12 元以上"),
        ("冷修", "停窑不是退出，价格一回暖就能重新点火"),
        ("供给", "停产约 6.9 万吨/日，占在产产能差不多一半"),
        ("需求", "1 月需求转弱预期，行业库存 205.88 万吨"),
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
        "价格三年",
        "2.0mm 光伏玻璃价格（元/平方米）",
        source="来源：华夏能源网、硅业分会（2026-12）。",
        punch="18.25 → 8.25 → 11 元。",
        foot="说明：高点、低点为阶段报价，12 月为均价口径。")

    vbars(ax, [
        ("2024 年高点", 18.25, SLATE),
        ("2026 年 6 月低点", 8.25, NAVY),
        ("2026 年 12 月", 11.0, RED),
    ], x0=0.060, base_y=0.385, max_h=0.275, width=0.190, gap=0.120,
        scale=22.0, label_size=7.4, value_size=10.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "两年跌了 55%，出清四成产能，价格才回到 11 元",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "国金证券预计 2027 年价格区间 9.5—12 元/平方米，弱修复、难暴涨。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_玻璃价格")


def fig3():
    fig, ax = page(
        "三层账",
        "光伏玻璃这条链：窑炉、玻璃厂、组件厂",
        source="来源：公开资料（2026-12）。",
        punch="停而不退的产能，压住了价格的顶。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("窑炉", NAVY, "停而不退",
         "在产 6.69\n万吨/日、\n开工率 45%；\n停产约 6.9\n万吨/日；\n在建约 2.5\n万吨/日；\n冷修可以\n再点火；\n产能随时\n复活。",
         "卡点", "供给弹性大"),
        ("玻璃厂", RED, "行业亏损",
         "2.0mm 11 元；\n头部现金成本\n8.5—9 元；\n二线 11—12 元；\n龙头前三季\n亏 8.36 亿；\n12 家企业\n仅信义微利；\n也有企业\n破产、停产。",
         "卡点", "卖一吨亏一吨"),
        ("组件厂", TEAL, "压价采购",
         "玻璃是组件\n成本占比\n最高的辅材；\n组件跌幅收窄，\n对玻璃端\n持续压价；\n2027 年 1 月\n需求预期转弱；\n库存 205.88\n万吨。",
         "结果", "压价传导"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
