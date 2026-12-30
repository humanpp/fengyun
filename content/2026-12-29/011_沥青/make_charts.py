# -*- coding: utf-8 -*-
"""《沥青4417元一吨同比涨五成，炼厂开工只有20.9%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "沥青：价格在涨，开工很低",
        source="来源：生意社、中信期货、行业资讯（2026-12-28）。",
        punch="同比 +50.26%，开工率只有 20.9%。",
        foot="说明：价格为生意社基准价；开工率为样本企业周度口径。")

    kpi_row(ax, [
        ("沥青现货价", "4,417.5 元/吨", "同比 +50.26%、月内 -11.65%", RED),
        ("炼厂开工率", "20.9%", "环比 +0.6 个百分点，仍处低位", NAVY),
        ("厂库库存", "36.8 万吨", "较 12 月 21 日 +0.2 万吨", SLATE),
        ("社会库库存", "26.9 万吨", "较 12 月 21 日 -1.1 万吨", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么价格涨、开工低：三件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("重油紧", "地方炼厂要用巴士拉中质/重质原油，以布伦特升水 15—20 美元采购"),
        ("开工低", "重油到港不足，炼厂宁可少产；开工率 20.9%，仍低于近年同期"),
        ("原油涨", "布伦特 88.22 美元、同比 +41.74%，沥青成本支撑强"),
        ("需求淡", "北方施工停工、南方转弱；冬储合同托底，但刚需疲软"),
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
        "库存",
        "沥青库存（万吨，2026-12-24）",
        source="来源：行业资讯（2026-12-24/28）。",
        punch="厂库 36.8 万吨，社会库 26.9 万吨。",
        foot="说明：为样本企业统计口径，厂库与社会库不重复计算。")

    vbars(ax, [
        ("厂库库存", 36.8, NAVY),
        ("社会库库存", 26.9, TEAL),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.220, gap=0.160,
        scale=50.0, label_size=8.2, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "库存不高、需求不旺：沥青价格在「成本底」和「需求顶」之间震荡",
            fontsize=7.8, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "厂库 36.8 万吨、周增 0.2 万吨；社会库 26.9 万吨、周减 1.1 万吨。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_库存")


def fig3():
    fig, ax = page(
        "三层账",
        "沥青这条链：重油、炼厂、需求",
        source="来源：中信期货、行业资讯（2026-12-28）。",
        punch="沥青的底在重油，顶在道路需求。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("重油", NAVY, "稀缺定价",
         "地方炼厂以\n布伦特升水\n15—20 美元\n采购巴士拉\n中质/重质\n原油；\n重油到港不足，\n炼厂开工\n受限；\n供应恢复看\n到港节奏。",
         "状态", "成本与原料"),
        ("炼厂", RED, "开工 20.9%",
         "开工率 20.9%、\n环比 +0.6\n个百分点；\n东明、岚桥、\n新海等复产；\n西南主力\n炼厂 1 月\n排产下调；\n厂库 36.8\n万吨。",
         "状态", "低开工挺价"),
        ("需求", TEAL, "冬储托底",
         "北方施工\n停工、南方\n转弱；\n冬储合同\n释放，对淡季\n价格有支撑；\n刚需疲软；\n贸易商不\n追高。",
         "状态", "淡季有价无市"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
