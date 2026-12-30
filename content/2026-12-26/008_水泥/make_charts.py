# -*- coding: utf-8 -*-
"""《全国水泥341元一吨：窑线停得最多，库容反而升了》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "水泥价格、库存与煤价",
        source="来源：我的钢铁网（2026-12-25）、生意社（2026-12-25）。",
        punch="窑停到最多，价格还在 341 元。",
        foot="说明：水泥指数为全国口径，库容比为重庆地区口径。")

    kpi_row(ax, [
        ("全国水泥价格指数", "341.44 元", "12 月 25 日，微跌 0.09%", RED),
        ("本周跌幅", "-0.43%", "12 月 21—25 日", NAVY),
        ("重庆库容比", "62.69%", "环比微升，熟料运转率持平", SLATE),
        ("动力煤（5,500 大卡）", "1,110.75 元", "元/吨，日涨 0.68%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "三个方向相反的数据", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("供给", "窑线运转率创年内新低，华北全面停窑，出库量再创新低"),
        ("价格", "全国水泥价格指数 341.44 元/吨，本周跌 0.43%，跌幅收窄"),
        ("库存", "水泥库容率由降转升；重庆库容比 62.69%，价格 360—370 元/吨"),
        ("成本", "秦皇岛 5,500 大卡动力煤 1,111 元/吨（月 +103 元），成本支撑增强"),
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
        "价格与煤价",
        "一吨水泥 vs 一吨煤（元/吨）",
        source="来源：我的钢铁网（2026-12-25）、生意社（2026-12-25）。",
        punch="煤一吨 1,110 元，水泥一吨 341 元。",
        foot="说明：重庆水泥取 360—370 元/吨中值；动力煤为 5,500 大卡均价。")

    vbars(ax, [
        ("全国水泥", 341.44, NAVY),
        ("重庆水泥（中值）", 365, SLATE),
        ("动力煤 5,500 大卡", 1110.75, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.190, gap=0.110,
        scale=1200.0, label_size=8.2, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "全国水泥 341.44 元/吨、重庆 360—370 元/吨，动力煤 1,110.75 元/吨",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "煤价上涨增强成本支撑，但也说明：水泥厂的成本线并没有降。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_价格与煤价")


def fig3():
    fig, ax = page(
        "三层账",
        "供给、需求、库存：谁在收缩、谁在拖累",
        source="来源：我的钢铁网（2026-12-25）、国家统计局。",
        punch="窑停得再多，工地不开工，水泥还是卖不掉。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("供给", NAVY, "停窑最多",
         "窑线运转率创\n年内新低；\n华北全面停窑；\n出库量再创\n年内新低；\n行业预计下周\n340—343 元/吨\n弱势筑底。",
         "停窑最多", "价格没起色"),
        ("需求", RED, "需求更弱",
         "重庆消费量\n环比 -3.15%\n至 3.07 万吨；\n水泥实物量\n连降两周；\n前 11 月地产\n投资 -22%、\n竣工 -27.7%。",
         "需求更弱", "工地暂停工"),
        ("库存", TEAL, "由降转升",
         "水泥库容率由降\n转升；重庆库\n容比 62.69%；\n全国指数\n341.44 元/吨\n（周 -0.43%）；\n煤价 1,110.75\n元/吨（+0.68%）。",
         "压库", "成本线托底"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
