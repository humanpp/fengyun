# -*- coding: utf-8 -*-
"""《LED 电源涨 15%，一盏灯的成本只多 1%—6%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "三个关键数",
        "上游涨得凶，整灯只涨几个点",
        source="来源：恒彩电子 2026 引英飞特调价通知；三个皮匠报告 2026。",
        punch="涨价是止跌，不是增利。",
        foot="说明：电源占整灯成本存在 5%—10% 与 20%—40% 两种口径。")

    kpi_row(ax, [
        ("电源涨幅", "5—15%", "两轮：3 月与 9 月", RED),
        ("整灯成本", "+1—6%", "按 25% 占比测算", NAVY),
        ("驱动 IC 代工", "+15—25%", "晶圆被 AI 抢占", SLATE),
        ("发调价函企业", "180 家+", "封装与电源最集中", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "一盏灯的钱花在哪", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("芯片", "约 15%。"),
        ("封装", "20%—30%，金银铜占封装成本七成以上。"),
        ("散热与结构", "约 20%。"),
        ("驱动电源", "5%—10%（均值口径）；工程灯具可到 20%—40%。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_三个关键数")


def fig2():
    fig, ax = page(
        "传导有温差",
        "上游涨得猛，下游涨得慢",
        source="来源：三个皮匠报告 2026；古镇灯饰传媒 2026。",
        punch="越靠近终端，越难涨价。",
        foot="说明：毛利率为企业 2025 年度综合口径。")

    hbars(ax, [
        ("联域股份", 18.98, GRAY),
        ("立达信照明", 26.15, SLATE),
        ("三雄极光", 29.18, NAVY),
        ("欧普照明", 39.33, TEAL),
    ], x_right=0.780, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{}%", label_size=8.6, value_size=9.4, scale=40.0)

    card(ax, 0.045, 0.285, 0.900, 0.190, LIGHT, face=PALE)
    ax.text(0.068, 0.448, "同样是照明，毛利差一倍", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.430, 0.430], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("价格", "2022—2025 年主流产品均价累计降 30%—40%。"),
        ("毛利", "行业平均毛利率下滑约一半。"),
        ("结果", "涨一两个点的成本，正压在那点薄毛利上。"),
    ]
    y = 0.398
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_传导与口径")


def fig3():
    fig, ax = page(
        "谁在链条上吃亏",
        "三种位置，三种命运",
        source="来源：古镇灯饰传媒 2026；恒彩电子 2026。",
        punch="卖材料的涨价能传下去，卖整机的被渠道挡住。",
        foot="说明：替换电源需核对电流档、调光协议、防护等级、认证与尺寸。")

    columns(ax, [
        ("上游", RED, "能涨",
         "金银铜大涨，\n驱动 IC 代工价\n涨 15%—25%。\n\n产能被 AI 抢占，\n涨价有底气。",
         "处境", "涨得猛，\n但也不一定\n拿得到货。"),
        ("中游", NAVY, "两头受挤",
         "电源涨 5%—15%，\n但下游议价强，\n无法一次传完。\n\n内部降本空间\n已经见底。",
         "处境", "涨价是止跌，\n不是增利。"),
        ("下游", TEAL, "最难涨",
         "整灯只涨 1%—6%。\n\n终端价被电商\n和渠道锚定，\n过心理价位\n销量立刻掉。",
         "处境", "珠三角灯具厂\n多在\n这一头。"),
    ], y=0.190, h=0.500, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_谁在链条上吃亏")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
