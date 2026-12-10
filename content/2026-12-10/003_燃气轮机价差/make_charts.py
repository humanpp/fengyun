# -*- coding: utf-8 -*-
"""《同一台燃气轮机，美国报 5 亿，中国厂赚铸件的钱》配套图表

事实口径：
  · 应流股份 2026 前三季营收 29.43 亿 +38.74%，归母净利 3.71 亿 +26.29%。
  · 境外收入占主营 48.98%；两机在手订单占全部在手订单 70%。
  · 重燃约 800 美元/千瓦，航改型 1800—2000 美元/千瓦。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, vbars)


def fig1():
    fig, ax = page(
        "翻倍与两成",
        "一家燃机零件企业前三季度的四个数",
        source="来源：应流股份 2026 年三季报与中报。",
        punch="收入增 38.74%，利润只增 26.29%。",
        foot="说明：两机为航空发动机与燃气轮机业务；订单占比为中报口径。")

    kpi_row(ax, [
        ("营收增速", "+38.74%", "29.43 亿元", RED),
        ("净利增速", "+26.29%", "3.71 亿元", TEAL),
        ("境外收入占比", "48.98%", "中报口径 8.94 亿元", NAVY),
        ("两机订单占比", "70%", "在手订单口径", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "12 个点的差额，差在位置上", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("放量的", "铸件毛坯与精铸件，按吨与按件计价，价格随行就市。"),
        ("赚钱的", "热端叶片成品与整机调试，按型号与按千瓦计价。"),
        ("转折点", "贝克休斯把单工序供货升级为铸造加工涂层一体化成品。"),
        ("一句话", "订单翻倍是量的翻倍，利润只涨两成是价的没动。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_翻倍与两成")


def fig2():
    fig, ax = page(
        "按吨、按件、按千瓦",
        "同一条链，三种计价方式",
        source="来源：公司公开披露与产业链调研，2026-12。",
        punch="稀缺程度决定计价方式，计价方式决定利润留在哪一段。",
        foot="说明：毛利分层为行业通行判断，不同企业与型号差异较大。")

    columns(ax, [
        ("按吨卖", SLATE, "铸件毛坯",
         "高温合金熔炼与浇注\n以重量和合格率计价\n客户看批次一致性\n全球能干的不止一家",
         "利润最薄", "竞争最充分\n扩产最快"),
        ("按件卖", NAVY, "精铸叶片",
         "按型号与级别计价\n铸造加工涂层打包\n门槛在工艺与认证\n产线要跑三年不出事",
         "利润居中", "进得去难\n站得住更难"),
        ("按千瓦卖", RED, "整机",
         "重燃约 800 美元/千瓦\n航改 1800—2000\n含余热锅炉与调试\n定价权在这一层",
         "利润最厚", "能干的三四家\n订单排到后年"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_按吨按件按千瓦")


def fig3():
    fig, ax = page(
        "三档价格",
        "燃气轮机每千瓦的报价（美元）",
        source="来源：燃气轮机板块调研纪要 2026-12-01，经东方财富 2026-12-05 转述。",
        punch="同一台机器，卖到数据中心和卖到电厂，不是一个价。",
        foot="说明：价格为调研口径区间值，随机型、配置与交付条件差异很大。")

    vbars(ax, [
        ("重型燃机", 800, NAVY),
        ("航改型低端", 1800, TEAL),
        ("航改型高端", 2000, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.130, gap=0.105,
        scale=2000.0, label_size=9.0, value_size=12.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "为什么航改贵 2.5 倍", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "核心机沿用航发成熟设计，体积小、启停快；买家是数据中心，要电要得快，快就值溢价。",
            fontsize=7.4, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_三档价格")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
