# -*- coding: utf-8 -*-
"""《三天签下8.6吉瓦时，中国储能在德国拿了大单》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "海博思创德国储能订单：三天、三座电站",
        source="来源：国信证券（2026-12-26）、EqualOcean（2026-12-26）。",
        punch="三天 8.6 吉瓦时，整站交付到德国。",
        foot="说明：8.6 吉瓦时为签约口径（含意向），实际交付以合同为准。")

    kpi_row(ax, [
        ("三天德国订单", "8.6 吉瓦时", "含意向，三座独立储能电站", RED),
        ("GESI 两座电站", "7 吉瓦时", "Alfstedt 3 + Bergrheinfeld 4", NAVY),
        ("LEAG 电站", "1.6 吉瓦时", "Mehrum 原燃煤电厂厂址", SLATE),
        ("海博思创前三季营收", "114.34 亿元", "同比 +44.51%；净利 +85.65%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "三座德国电站的位置与角色", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("LEAG", "Mehrum 电站：原燃煤电厂厂址，1.6GWh，海博思创负责系统集成与并网调试"),
        ("GESI", "Alfstedt 3GWh（近北海风电区）、Bergrheinfeld 4GWh（近南北输电通道）"),
        ("交付", "均计划 2029 年投运，具备黑启动能力；采用 HyperBlock M 模块化系统"),
        ("业绩", "2026 前三季营收 114.34 亿元（+44.51%）、归母净利 11.56 亿元（+85.65%）"),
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
        "三天订单",
        "三座德国独立储能电站的容量（吉瓦时）",
        source="来源：EqualOcean（2026-12-26）、国信证券（2026-12-26）。",
        punch="3 + 4 + 1.6 = 8.6 吉瓦时。",
        foot="说明：GESI 两座电站 2029 年投运，Mehrum 为 LEAG 合作项目。")

    vbars(ax, [
        ("Alfstedt", 3.0, NAVY),
        ("Bergrheinfeld", 4.0, RED),
        ("Mehrum", 1.6, TEAL),
    ], x0=0.080, base_y=0.385, max_h=0.275, width=0.200, gap=0.130,
        scale=4.4, label_size=7.8, value_size=11.2, unit=" 吉瓦时")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "GESI：Alfstedt 3GWh + Bergrheinfeld 4GWh；LEAG：Mehrum 1.6GWh",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三天合计 8.6 吉瓦时；中国储能企业从「卖电芯」走向「建整站」。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三天订单")


def fig3():
    fig, ax = page(
        "三层账",
        "系统集成、电芯、海外市场：谁赚哪一段",
        source="来源：国信证券、鑫椤资讯、华夏能源网（2026-12）。",
        punch="卖电芯是价格战，建电站是资格战。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("系统集成", NAVY, "8.6 吉瓦时",
         "海博思创三天\n签下 8.6 吉瓦时\n（含意向）；\n承担设计、\n设备采购、\n施工、并网、\n运维；2026\n前三季营收\n114.34 亿元\n（+44.51%）；\n净利 11.56 亿元\n（+85.65%）。",
         "整站交付", "利润更厚"),
        ("电芯", RED, "0.32—0.37 元",
         "本周储能电芯\n整体报价\n0.32—0.37\n元/瓦时；\n宁德墨西哥\n1.64GWh；\n瑞浦日本 1GWh、\n印度 1.1GWh；\nSK On 9GWh；\n三星 SDI\n10GWh。",
         "电芯 0.32", "国内价格战"),
        ("海外市场", TEAL, "2029 年",
         "德国：LEAG\n1.6GWh、GESI\n7GWh、不来梅\n1.4GWh；\n阳光电源\nBoxberg 1000\n1GW/4GWh；\n北美中标超\n2GWh；首次\n进入加拿大。",
         "2029 投运", "本地化交付"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
