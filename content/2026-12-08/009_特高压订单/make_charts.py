# -*- coding: utf-8 -*-
"""《580 亿的特高压订单，五家企业拿走了七成》配套图表

事实口径：
  · 2023 年 415 亿、2025 年 220 亿、2026 年有望超 580 亿（券商测算）。
  · 第三批前五家：西电 26.32、特变 23.12、许继 12.45、南瑞 7.56、平高 7.50 亿元。
  · 直流核准到开工 3 个月、开工到投运 26 个月；交流 4 与 20 个月。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, vbars)


def fig1():
    fig, ax = page(
        "三年走了一条 V 字",
        "国网特高压设备年度招标额（亿元）",
        source="来源：华泰证券研报 2026-11-30，经证券时报引述。",
        punch="580 亿是券商测算，不是官方口径，但方向可靠。",
        foot="说明：2026 年为含第六批的测算值，实际中标金额会有出入。")

    vbars(ax, [
        ("2023 年", 415, GRAY),
        ("2025 年", 220, NAVY),
        ("2026 年", 580, RED),
    ], x0=0.105, base_y=0.520, max_h=0.230, width=0.150, gap=0.115,
        scale=600.0, unit="", label_size=8.6, value_size=12.5)

    kpi_row(ax, [
        ("第六批", "250 亿", "24 标段 166 包", RED),
        ("前五批累计", "334 亿", "含葛南直流改造", NAVY),
        ("较 2025 年", "2.6 倍", "220 亿 → 580 亿", TEAL),
        ("较 2023 峰值", "+40%", "415 亿 → 580 亿", SLATE),
    ], x0=0.050, y=0.280, w_each=0.216, h=0.150, gap=0.024)

    save(fig, "图1_招标额")


def fig2():
    fig, ax = page(
        "第三批，五家拿七成",
        "2026 年第三批特高压设备中标金额（亿元）",
        source="来源：证券日报，经证券时报 2026-12-02 引述。",
        punch="剩下的三成，要由几十家企业分。",
        foot="说明：单批次口径，不同批次因标的构成不同会有波动。")

    hbars(ax, [
        ("中国西电", 26.32, RED),
        ("特变电工", 23.12, NAVY),
        ("许继电气", 12.45, TEAL),
        ("国电南瑞", 7.56, SLATE),
        ("平高电气", 7.50, GRAY),
    ], x_right=0.800, y_top=0.770, step=0.062, bar_h=0.050,
        value_fmt="{:.2f}", label_size=8.8, value_size=9.4, scale=26.32)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "为什么进不来新的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("技术", "±800 千伏以上，绝缘、散热、抗震都是极限工程。"),
        ("认证", "一台 1000 千伏变压器，全套试验要一年以上。"),
        ("业绩", "没做过就不能投标，不能投标就永远没业绩。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.124, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_五家份额")


def fig3():
    fig, ax = page(
        "中标到收入，隔着两年",
        "两种工程的节奏（月）",
        source="来源：华泰证券研报，经网易 2026-12 引述。",
        punch="26 个月投运，再分批验收，收入才一段一段确认。",
        foot="说明：为行业平均间隔，具体工程受征地、跨越、交付影响。")

    columns(ax, [
        ("直流工程", RED, "3 个月 + 26 个月",
         "· 核准到开工 3 个月\n"
         "· 开工到投运 26 个月\n"
         "· 换流阀是核心设备\n"
         "· 电压 ±800 至 ±1100 千伏\n"
         "· 跨省远距离送电主力",
         "节奏", "2026 中标\n2028 才见收入\n分批验收确认"),
        ("交流工程", NAVY, "4 个月 + 20 个月",
         "· 核准到开工 4 个月\n"
         "· 开工到投运 20 个月\n"
         "· 主设备是变压器与 GIS\n"
         "· 一台变压器几百吨\n"
         "· 运输要拆收费站",
         "节奏", "比直流快半年\n但同样要\n分批交付"),
    ], y=0.300, h=0.420, x0=0.045, gap=0.030, w=0.440)

    save(fig, "图3_两种工期")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
