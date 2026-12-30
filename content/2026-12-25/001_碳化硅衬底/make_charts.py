# -*- coding: utf-8 -*-
"""《碳化硅衬底两年跌了七成，一片只卖1500元谁在亏》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "一片碳化硅衬底的价格与成本账",
        source="来源：雪球专栏（2026-12-20）、行家说 Research（2026-12-22）、百度百科。",
        punch="产能是需求的八倍，价格跌了七成。",
        foot="说明：价格为区间中值口径，不同规格与长协价存在差异。")

    kpi_row(ax, [
        ("6 英寸衬底", "1,000—2,000 元", "2023 年为 4,000—6,000 元/片", RED),
        ("8 英寸衬底", "3,000—4,000 元", "2023—24 年为 8,000—10,000 元", NAVY),
        ("全球衬底产能", "596 万片", "2026 年同比 +31%（折 6 英寸）", SLATE),
        ("衬底占器件成本", "约 47%", "加外延约 23%，合计约七成", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么价格跌得比需求快", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("扩产", "2024 年中国 6 英寸设计产能超 1,300 万片，全球需求约 150 万片"),
        ("集中", "6 英寸产品同质化，报价按周变，客户三家比价"),
        ("挤压", "衬底加外延占器件成本近七成，下游降价先压衬底"),
        ("升级", "8 英寸切芯片数约 2.25 倍，成本降约 35%"),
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
        "两代尺寸",
        "6 英寸与 8 英寸衬底价格变化（元/片，区间中值）",
        source="来源：雪球专栏援引华金电子（2026-12-20）。",
        punch="6 英寸跌掉七成，8 英寸跌掉六成。",
        foot="说明：2023—24 年 8 英寸为研发期报价，2026 年为量产报价，取区间中值。")

    vbars(ax, [
        ("6 英寸 2023", 5000, NAVY),
        ("6 英寸 2026", 1500, RED),
        ("8 英寸 2023—24", 9000, SLATE),
        ("8 英寸 2026", 3500, TEAL),
    ], x0=0.090, base_y=0.385, max_h=0.275, width=0.150, gap=0.080,
        scale=10000.0, label_size=8.4, value_size=11.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "6 英寸：4,000—6,000 元 → 1,000—2,000 元；8 英寸：8,000—10,000 元 → 3,000—4,000 元",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "行业测算：8 英寸单片面积是 6 英寸的 1.78 倍，切芯片数约 2.25 倍，综合成本降约 35%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_两种尺寸")


def fig3():
    fig, ax = page(
        "三层账",
        "衬底跌价，谁扛、谁压、谁等",
        source="来源：雪球专栏、行家说 Research、天岳先进调研（2026-12-22）。",
        punch="技术很值钱，技术在扩产面前也会掉价。",
        foot="说明：为产业链分工描述，不指向具体企业。")

    columns(ax, [
        ("衬底厂", NAVY, "红海",
         "6 英寸 1,000—\n2,000 元/片；2024\n年设计产能超\n1,300 万片，全球\n需求约 150 万片；\n只卖衬底的企业\n普遍亏损；8 英寸\n良率向 80% 靠拢。",
         "成本底", "良率与 8 英寸\n决定生死。"),
        ("器件厂", RED, "先压价",
         "衬底占成本约\n47%，外延约 23%，\n合计近七成；车规、\n光伏终端降价，\n向上压价动机强；\n8 英寸已通过车\n规认证，进入稳\n定批量供货。",
         "议价", "谁有客户\n谁定价。"),
        ("下游应用", TEAL, "等降本",
         "800 伏平台带动\n碳化硅需求；2026\n年全球产值超\n50 亿美元、同比\n约 +30%；但 8 英\n寸良率与 12 英寸\n配套还没跟上，\n降本慢于扩产。",
         "节奏", "技术降本\n慢于扩产。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
