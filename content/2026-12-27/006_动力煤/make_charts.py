# -*- coding: utf-8 -*-
"""《秦皇岛煤价1101元一吨，华南电厂进口煤只肯给716元》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "动力煤：内贸高点与进口投标价",
        source="来源：我的钢铁网（2026-12-25）。",
        punch="北方港口 1,101 元，南方电厂 716 元。",
        foot="说明：秦皇岛为 5,500 大卡平仓价；进口为 3,800 大卡投标价。")

    kpi_row(ax, [
        ("秦皇岛 5,500 大卡", "1,101 元", "元/吨，12 月 25 日阶段高点", RED),
        ("广州港 5,500 大卡", "1,160—1,180 元", "元/吨，上调 10—20 元", NAVY),
        ("华南电厂 1 月进口煤", "716 元", "3,800 大卡投标价，前日 742 元", SLATE),
        ("印尼 3,800 大卡", "86 美元", "离岸价，巴拿马船主流报价", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "内贸强、进口弱的三个原因", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("供给", "年末煤矿完成年度任务停产检修增多，安全监管趋严，主产地产量回落"),
        ("需求", "多地大幅降温，电厂负荷提升、部分机组接近满负荷，去库加快"),
        ("进口", "印尼 3,800 大卡离岸价 86 美元；华南电厂投标 716 元、前日 742 元"),
        ("流标", "终端对高价抵触，贸易商不愿亏本卖，进口煤流标频发"),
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
        "秦皇岛煤价",
        "秦皇岛港动力煤平仓价（元/吨，按热值）",
        source="来源：我的钢铁网、行业报价（2026-12-25）。",
        punch="5,500 大卡 1,101 元，4,500 大卡 877 元。",
        foot="说明：平仓价含税，热值单位为千卡/千克。")

    vbars(ax, [
        ("5,500 大卡", 1101, RED),
        ("5,000 大卡", 1000, NAVY),
        ("4,500 大卡", 877, SLATE),
    ], x0=0.150, base_y=0.385, max_h=0.275, width=0.210, gap=0.130,
        scale=1200.0, label_size=8.4, value_size=11.2, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "秦皇岛 5,500 大卡 1,101 元（另有 1,109 元口径）；广州港 1,160—1,180 元，宁波港 1,260—1,280 元",
            fontsize=7.8, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "华南电厂 1 月 3,800 大卡进口煤投标价 716 元/吨，较前一日 742 元明显回落。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_秦皇岛煤价")


def fig3():
    fig, ax = page(
        "三层账",
        "内贸、进口、需求：谁在涨、谁在扛",
        source="来源：我的钢铁网、中国太原煤炭交易中心（2026-12-25）。",
        punch="煤矿赚周期的钱，贸易商赚波动，电厂扛成本。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("内贸", NAVY, "1,101 元",
         "秦皇岛 5,500\n大卡 1,101 元；\n广州港 1,160—\n1,180；宁波港\n1,260—1,280；\n鄂尔多斯坑口\n820—920 元；\n年末煤矿检修\n增多、开工\n率回落，北港\n库存下降。",
         "涨 1,101", "供给先缩"),
        ("进口", RED, "716 元",
         "印尼 3,800 大卡\n离岸价 86 美元；\n华南电厂 1 月\n3,800 大卡投标\n716 元，前日\n742 元；流标\n频发；澳洲\n5,500 大卡到岸\n119—120 美元；\n俄罗斯 5,500\n大卡 141 美元。",
         "投标 716", "终端抵触"),
        ("需求", TEAL, "满负荷",
         "多地大幅降温，\n取暖用电需求\n增强；电厂负荷\n提升、部分机组\n接近满负荷；\n电厂去库加快；\n甲醇、尿素等\n煤化工开工\n维持相对高位；\n太原指数看涨\n情绪升温。",
         "负荷高", "冬季刚需"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
