# -*- coding: utf-8 -*-
"""《山西56座煤矿停产，焦煤期货一天跌了2.39%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "焦煤：供给收缩与下跌的价格",
        source="来源：期货日报（2026-12-26）、我的钢铁网（2026-12-25）。",
        punch="上游停产，下游不接，价格就跌。",
        foot="说明：停产煤矿为山西口径，不含 5·22 前长期停产矿井。")

    kpi_row(ax, [
        ("山西停产煤矿", "56 座", "12 月 24 日，创 10 月以来新高", RED),
        ("涉及产能", "5,990 万吨", "不含长期停产矿井", NAVY),
        ("焦煤期货主力", "1,387 元", "12 月 25 日收盘，周涨 0.69%", SLATE),
        ("单日跌幅", "-2.39%", "12 月 25 日日盘", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么煤矿停产、焦煤反而跌", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("供给", "灵石煤矿事故 + 年末煤矿完成年度任务，12 月 24 日停产 56 座、5,990 万吨"),
        ("需求", "日均铁水 223.14 万吨（-1.35）；钢厂盈利率 7.36%，按需采购、压价询盘"),
        ("现货", "临汾安泽主焦 2,160 元/吨（-20）；古县竞拍 2,040 元/吨，较 12-16 高点 -143"),
        ("进口", "16 港进口焦煤库存 637.85 万吨（+1.01）；甘其毛都蒙 5# 原煤 1,590 元/吨"),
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
        "五个产地",
        "12 月 25 日焦煤主要品种报价（元/吨）",
        source="来源：我的钢铁网（2026-12-25）、甘其毛都口岸报价。",
        punch="主焦 2,160，古县竞拍 2,040，蒙 5# 精煤 1,868。",
        foot="说明：为含税出厂/口岸自提口径，不同煤种与品质不可直接比较。")

    vbars(ax, [
        ("临汾安泽", 2160, NAVY),
        ("灵石主焦", 2131, SLATE),
        ("临汾古县", 2040, NAVY),
        ("介休中硫配", 1940, SLATE),
        ("蒙 5# 精煤", 1868, RED),
    ], x0=0.070, base_y=0.385, max_h=0.275, width=0.140, gap=0.050,
        scale=2300.0, label_size=7.4, value_size=10.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "临汾安泽主焦 2,160 元/吨（降 20 元）；古县竞拍 2,040 元/吨（较 12 月 16 日高点 -143 元）",
            fontsize=7.9, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "焦煤期货主力收 1,387 元/吨，日盘 -2.39%；周内最高 1,445.5、最低 1,352.0 元/吨。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_五个产地")


def fig3():
    fig, ax = page(
        "三层账",
        "煤矿、焦企、钢厂：谁在缩、谁在提、谁在压",
        source="来源：期货日报（2026-12-26）、我的钢铁网（2026-12-25）。",
        punch="下游比上游更冷，煤价就撑不住。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("煤矿", NAVY, "56 座",
         "12 月 24 日山\n西 56 座停产，\n产能 5,990 万\n吨；灵石事故\n与年末任务\n双重因素；\n安泽主焦 2,160\n元/吨（-20）；\n古县竞拍累计\n-143 元/吨。",
         "供给缩", "价格却松动"),
        ("焦企", RED, "2,002 元",
         "焦企持续亏损；\n焦炭首轮提涨\n落地；12 月\n25 日焦炭主力\n收 2,002 元/\n吨、跌 1.43%；\n16 港进口焦煤\n库存 637.85 万\n吨（+1.01）。",
         "在提涨", "空间有限"),
        ("钢厂", TEAL, "223.14 万吨",
         "12 月 25 日\n日均铁水\n223.14 万吨\n（-1.35）；\n247 家钢厂\n盈利率 7.36%\n（-2.16 个\n百分点）；\n按需采购、压价。",
         "需求降", "补库已收尾"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
