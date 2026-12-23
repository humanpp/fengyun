# -*- coding: utf-8 -*-
"""《内存涨了五倍：DDR5 颗粒从 8.7 美元涨到 48 美元》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "内存的四个数",
        "2026 年 DRAM 的涨价幅度",
        source="来源：同花顺财经（2026-12-08）、集邦咨询、CFM 闪存市场。",
        punch="一年时间，价格变成原来的 3.7 倍。",
        foot="说明：价格为合约价口径，季度涨幅为媒体披露的环比估算。")

    kpi_row(ax, [
        ("16Gb 合约价", "48美元", "2025 年 10 月是 8.7 美元", RED),
        ("一年累计涨幅", "274%", "按季度复利计算", NAVY),
        ("二季度季涨", "53%-58%", "服务器 DRAM 合约价", TEAL),
        ("原厂库存", "2-4周", "客户下单要等 40 周以上", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么内存会涨成这样", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("供给", "三家占 93.7%，产能被搬到 HBM 与服务器 DDR5"),
        ("需求", "AI 服务器把大容量内存条买空，DDR5 出货占比超九成"),
        ("价格", "32GB/64GB/96GB RDIMM 报到 1,030/1,800/3,025 美元"),
        ("手机", "LPDDR 焊死在主板上，换不了，只能整机涨价"),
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
        "季度环比",
        "四个季度连着涨",
        source="来源：同花顺财经（2026-12-08）。",
        punch="一季度翻倍，之后每个季度还在涨两成。",
        foot="说明：三星 DRAM 价格环比涨幅，单位 %；四季度同样约 20%。")

    vbars(ax, [
        ("2025 Q4\n（环比%）", 100, RED),
        ("2026 Q1\n（环比%）", 30, NAVY),
        ("2026 Q2\n（环比%）", 20, SLATE),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=110.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "按季度复利：2026Q4 比 2025Q4 累计涨 274.4%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条为环比涨幅，柱高按 110 归一；2026Q3、Q4 环比均约 20%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_四个季度")


def fig3():
    fig, ax = page(
        "三类买家",
        "谁抢得到，谁只能等",
        source="来源：公开报道与行业资料整理。",
        punch="有钱不够，还要提前两年付钱。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("云厂商", NAVY, "签长约、付预付款",
         "2—3 年\n长约。\n\n预付 10%—\n30%。\n\n比手机厂多付\n\n50%—60%。\n\n还派人\n驻场催货。",
         "优势", "锁产能，\n锁到 2027。"),
        ("手机厂", RED, "被挤到后面",
         "LPDDR\n\n封在主板上，\n\n换不了。\n\n大内存版本\n\n直接停产。\n\n成本只能\n写进售价。",
         "处境", "量缩价升，\n只能扛。"),
        ("二线厂", TEAL, "排队等货",
         "没长约，\n拿不到货。\n\n现货还要加\n30%—50%。\n\n订单排到\n\n一年以后。",
         "出路", "先锁量，\n再谈价。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三类买家")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
