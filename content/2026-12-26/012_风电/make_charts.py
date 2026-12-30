# -*- coding: utf-8 -*-
"""《陆上风机跌到1270元一千瓦，海上12兆瓦只剩5家能投》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "风电：陆上价格与海上门槛",
        source="来源：风电整机 2026 年中标机型信息、中国电建采购平台（2026-12-24）。",
        punch="陆上跌到 1,270 元，海上只剩 5 家。",
        foot="说明：陆上报价分含塔筒与不含塔筒两种口径，不可直接混比。")

    kpi_row(ax, [
        ("陆上不含塔筒", "1,270 元", "元/千瓦，华润吐鲁番 1GW 项目", RED),
        ("最低报价", "1,249 元", "元/千瓦，中广核哈密第二候选人", NAVY),
        ("陆上含塔筒", "1,700—2,300 元", "元/千瓦，多项目区间", SLATE),
        ("海上 12MW 投标资格", "5 家", "东方电气、金风、明阳、中车、海装", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "陆上价格与海上门槛", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("陆上", "主力机型 6.25—8.5MW；6.25MW 为央企集采最低准入门槛"),
        ("价格", "不含塔筒 1,249—1,270 元/千瓦；含塔筒集中在 1,700—2,300 元/千瓦"),
        ("海上", "中国能建 11GW 集采海上标段门槛 12MW，仅 5 家企业有投标资格"),
        ("塔筒", "汕尾红海湾三 18MW 6 套塔筒：4,790.38 万元 vs 5,098.85 万元"),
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
        "陆上报价",
        "四个陆上风电项目的中标/候选报价（元/千瓦）",
        source="来源：风电整机 2026 年中标机型信息。",
        punch="不含塔筒 1,249，含塔筒最高 2,304。",
        foot="说明：前两根为不含塔筒口径，后两根为含塔筒口径，含塔筒包含塔筒成本。")

    vbars(ax, [
        ("哈密·不含", 1249, NAVY),
        ("吐鲁番·不含", 1270, SLATE),
        ("霍林郭勒·含", 1898, TEAL),
        ("昭平·含", 2298, RED),
    ], x0=0.090, base_y=0.385, max_h=0.275, width=0.150, gap=0.080,
        scale=2400.0, label_size=7.4, value_size=10.8, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "不含塔筒：哈密 1,249、吐鲁番 1,270；含塔筒：霍林郭勒 1,898、昭平 2,291—2,304（取中值 2,298）",
            fontsize=7.9, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "陆上含塔筒报价集中在 1,700—2,300 元/千瓦；国家电投贵州 6.25MW 项目电气风电报 2,110—2,386 元/千瓦。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_陆上报价")


def fig3():
    fig, ax = page(
        "三层账",
        "陆上、海上、塔筒：价格、门槛与交付",
        source="来源：风电整机 2026 年中标机型信息、中国电建采购平台（2026-12-24）。",
        punch="陆上比价格，海上比资格，塔筒比交付。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("陆上", NAVY, "1,270 元",
         "主力机型 6.25—\n8.5MW；6.25MW\n为央企集采\n最低门槛；\n不含塔筒\n1,249—1,270\n元/千瓦；\n含塔筒 1,700—\n2,300 元/千瓦；\nI 标段头尾价差\n超 5 亿元。",
         "1,270 元", "比价格"),
        ("海上", RED, "5 家",
         "12MW 为集采\n门槛；仅东方\n电气、金风、\n明阳、中车\n株洲所、中船\n海装 5 家能投；\n叶片超 115 米；\n阳江三山岛二\n500MW 合同\n12.8 亿元。",
         "仅 5 家", "比资格"),
        ("塔筒", TEAL, "4,790 万",
         "汕尾红海湾三\n506.4MW：\n12 台 16.7MW\n+ 17 台 18MW；\n18MW 6 套\n塔筒第一候选人\n4,790.38 万元，\n第二候选人\n5,098.85 万元，\n差约 308 万元。",
         "差 308 万", "比交付"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
