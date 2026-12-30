# -*- coding: utf-8 -*-
"""《一张显卡从1.5万涨到5.5万，内存条还出现大小倒挂》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "华强北 2026-12-29：显卡与内存的价签",
        source="来源：深圳商报·读创（2026-12-29）。",
        punch="RTX 5090 报 5.5 万，32G 内存比两根 16G 贵五成。",
        foot="说明：柜台零售报价，不同摊位、品牌有差异。")

    kpi_row(ax, [
        ("RTX 5090 柜台价", "5.5 万元", "首发价约 1.5 万—1.6 万元", RED),
        ("RTX 5080 柜台价", "1.2 万多元", "首发价约 8000 元", NAVY),
        ("DDR4 16G", "560—590 元", "较 900 多元高点回落三到四成", TEAL),
        ("DDR4 32G", "1700—1800 元", "较高点只回落约一成", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "涨价的四层传导", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("显存", "RTX 50 系用 GDDR7，与内存抢产能，供货紧、价格涨"),
        ("GPU", "英伟达优先把晶圆、封装给数据中心，游戏卡配额被挤"),
        ("品牌", "11 月初七彩虹、影驰、微星等上调 RTX 50 系列售价"),
        ("渠道", "柜台像报股票一样报价，一天之内能变上百元"),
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
        "大小倒挂",
        "同样 32G 内存，拼着买 vs 整条买（元）",
        source="来源：深圳商报·读创（2026-12-29）柜台报价。",
        punch="两根 16G 约 1100 元，一根 32G 最低 1700 元。",
        foot="说明：以 DDR4 柜台价计算，不含品牌差异。")

    vbars(ax, [
        ("两根 16G\n拼着买", 1120, TEAL),
        ("一根 32G\n整条买", 1700, RED),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.200, gap=0.110,
        scale=2000.0, label_size=7.4, value_size=10.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "「越是大容量的内存条越是缺货」——华强北商家",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "大容量颗粒更缺，容量越大溢价越高；小容量相对充裕，商家还能让价。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_内存倒挂")


def fig3():
    fig, ax = page(
        "三层账",
        "存储—显卡这条链：原厂、显卡厂、消费者",
        source="来源：公开报道（2026-12）。",
        punch="AI 排在前面，消费者排在后面。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("存储原厂", NAVY, "利润创新高",
         "三星、SK\n海力士、美光；\n2026 年存储\n价格涨约\n300%；\nHBM、服务器\n内存优先；\n消费级颗粒\n排产靠后；\n股价已回撤\n五到七成。",
         "卡点", "产能分配"),
        ("显卡厂", RED, "两头夹",
         "英伟达优先把\n晶圆、封装给\n数据中心；\nGDDR7 显存\n供货紧；\n品牌商 11 月\n起上调售价；\n渠道囤货惜售\n放大涨幅。",
         "卡点", "缺显存"),
        ("消费者", TEAL, "预算缩水",
         "RTX 5090\n5.5 万元；\n大学生 4000\n元预算只够\n买 4070；\n内存成本占\nPC 物料清单\n升至约 40%；\n整机厂降配。",
         "结果", "多花钱或降配"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
