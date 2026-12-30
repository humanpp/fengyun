# -*- coding: utf-8 -*-
"""《烧碱一吨亏579元，液氯跌到50元：以碱补氯不灵了》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "氯碱：一吨烧碱亏多少钱",
        source="来源：华泰期货、华闻期货、新湖期货（2026-12-27）。",
        punch="烧碱亏 579 元，液氯只卖 50 元。",
        foot="说明：为山东地区外购电口径，不同企业成本与产品结构差异较大。")

    kpi_row(ax, [
        ("烧碱利润", "-578.96 元", "山东外购电，每吨", RED),
        ("氯碱综合利润", "-528.96 元", "1 吨烧碱 + 0.886 吨液氯", RED),
        ("山东液氯", "50 元/吨", "一周 -30 元", NAVY),
        ("液碱厂库", "51.75 万吨", "同比 +17.02%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么「以碱补氯」算不过来：三个环节", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("联产", "一吨烧碱联产约 0.886 吨液氯，氯气难存、难运，必须就近消化"),
        ("液氯", "下游环氧丙烷 64.52%、环氧氯丙烷 40.75%，需求弱、价格跌"),
        ("烧碱", "最大下游氧化铝开工 81.15%、环比 -0.82 个百分点，还有减产风险"),
        ("库存", "液碱厂库同比 +17.02%，检修只能减供应、减不掉库存"),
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
        "三个价格",
        "山东地区氯碱产品价格（元/吨）",
        source="来源：华泰期货氯碱周报（2026-12-27）。",
        punch="50% 液碱 930 元，液氯只有 50 元。",
        foot="说明：液碱、液氯、片碱为不同形态与规格，仅作价格量级对比。")

    vbars(ax, [
        ("50% 液碱", 930, NAVY),
        ("32% 液碱", 580, TEAL),
        ("液氯", 50, RED),
    ], x0=0.140, base_y=0.385, max_h=0.275, width=0.200, gap=0.150,
        scale=1000.0, label_size=7.8, value_size=10.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "一吨烧碱，顺带出 0.886 吨液氯；液氯一跌，综合利润就被拖下去",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "山东氯碱企业周均综合毛利 -528.96 元/吨；液氯价格一周跌 30 元。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_价格对比")


def fig3():
    fig, ax = page(
        "三层账",
        "氯碱这条链：液氯下游、烧碱下游、供给",
        source="来源：华泰期货、华闻期货、新湖期货（2026-12-27）。",
        punch="烧碱的底，不在烧碱自己，在液氯。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("液氯端", NAVY, "卖不上价",
         "环氧丙烷开工\n64.52%；\n环氧氯丙烷\n40.75%；\n二氯甲烷\n81.02%；\n液氯 50 元\n一吨，一周\n跌 30 元。",
         "状态", "价格拖累"),
        ("烧碱端", RED, "需求转弱",
         "氧化铝开工\n81.15%、\n环比 -0.82\n个百分点；\n粘胶短纤\n90.11%；\n印染 46.81%；\n非铝淡季。",
         "状态", "需求不接"),
        ("供给端", TEAL, "检修撑价",
         "开工 76.8%；\n周产 78 万吨；\n下周负荷预期\n回升 77.3%；\n液碱厂库\n51.75 万吨、\n同比 +17.02%；\n新增产能\n仍在释放。",
         "状态", "库存压顶"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
