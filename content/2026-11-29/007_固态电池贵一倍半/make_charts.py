# -*- coding: utf-8 -*-
"""
《固态电池贵 1.5 倍，这就是它上不了车的原因》配套图表

事实口径（《2026中国固态电池行业发展蓝皮书》，经新浪财经 2026-11-27 引述）：
  · 全固态电芯单价约 2.80 元/Wh；高端车型可承受上限约 1.10 元/Wh。
  · 混合固液 2026 年出货预计 11.4GWh；全固态 2027 年约 2.3GWh、2030 年 21.9GWh。
  · 太蓝新能源潜江一期 500MWh 产线试生产（界面新闻 2026-11-24）。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, hbars, kpi_row)


def fig1():
    fig, ax = page(
        "2.80 元，和 1.10 元",
        "全固态电芯单价，对比高端车型能承受的电池成本上限",
        source="来源：《2026中国固态电池行业发展蓝皮书》，经新浪财经 2026-11-27 引述。"
               "两者口径可能不完全对应，按原文引用。",
        punch="技术问题可以靠研发解决，成本问题只能靠规模和时间。",
        foot="事实来源：全固态电芯约 2.80 元/Wh；高端车型可承受上限约 1.10 元/Wh。")

    hbars(ax, [
        ("全固态电芯（当前）", 2.80, RED),
        ("高端车型可承受上限", 1.10, NAVY),
    ], x_right=0.790, y_top=0.665, step=0.130, bar_h=0.080,
        value_fmt="{:.2f} 元/Wh", label_size=8.8, value_size=10.0, scale=2.80)

    card(ax, 0.045, 0.300, 0.900, 0.180, LIGHT, face="white")
    ax.text(0.068, 0.455, "差 1.5 倍，是什么概念", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.435, 0.435], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.398, "这不是「贵一点」，是贵出了一辆紧凑型车的价钱。",
            fontsize=8.2, color=RED, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.355, "任何一家车企，都没法在主力车型上承担这个成本。",
            fontsize=8.0, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图1_单价差了多少")


def fig2():
    fig, ax = page(
        "装到一辆 75 度电的车上",
        "按两种单价各算一遍，差出十几万",
        source="说明：本图为示意性测算（75kWh 电池包），非具体车型数据。",
        punch="12.75 万元，就是固态电池从实验室走到车库要跨过的距离。",
        foot="说明：测算未含 PACK、BMS 与税费差异，仅用于说明量级。")

    kpi_row(ax, [
        ("按当前单价", "21.0 万元", "2.80 元/Wh × 75kWh", RED),
        ("按可接受上限", "8.25 万元", "1.10 元/Wh × 75kWh", NAVY),
        ("差额", "12.75 万元", "相当于一辆紧凑型车", TEAL),
    ], x0=0.045, y=0.570, w_each=0.283, h=0.145, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.190, LIGHT, face="white")
    ax.text(0.068, 0.462, "所以它先去了别的地方", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.442, 0.442], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("机器人", "整机几十万，电池贵几千块，占比很小。"),
        ("低空飞行器", "每克重量都影响滞空，价格敏感度低。"),
        ("电动摩托", "迭代快、认证门槛低，适合早期验证。"),
    ]
    y = 0.405
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.5, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图2_装到车上差多少")


def fig3():
    fig, ax = page(
        "降本要靠三件事",
        "规模化、材料国产化、良率提升",
        source="来源：基于公开信息的路径归纳；出货预测据蓝皮书（经新浪财经 2026-11-27 引述）。",
        punch="没有规模就没有成本下降，没有成本下降就没有规模。",
        foot="说明：本图为降本路径的分析，不含具体的时间表承诺。")

    flow(ax, [
        ("规模化", "2.3GWh → 21.9GWh\n近十倍增长", NAVY),
        ("材料国产化", "硫化锂产能扩张\n价格下行", TEAL),
        ("良率提升", "60% → 90%\n成本可降三分之一", SLATE),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "时间表的现实感", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.412, "三件事同时推进，全固态电芯降到 1.5 元/Wh 左右，乐观估计要到 2030 年前后。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "而要接近 1.10 元/Wh，还需要更久。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "规划里写的是「2030 年初步实现规模化应用」——「初步」两个字很重要。",
            fontsize=8.0, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图3_降本靠三件事")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
