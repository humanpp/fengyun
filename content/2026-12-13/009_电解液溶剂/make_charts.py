# -*- coding: utf-8 -*-
"""《溶剂跌了两成，开工不到六成：产能过剩比缺货更难受》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "一个月的三段",
        "跌、跌、反弹，反弹靠的是检修",
        source="来源：卓创资讯 2026-11-27；Claight 价格监测 2026-12-03。",
        punch="一个靠停车撑起来的价格，是撑不住的。",
        foot="说明：山东市场承兑出厂参考价，不同结算方式与区域有差异。")

    kpi_row(ax, [
        ("11 月均价", "4,423 元/吨", "环比 -16.70%", RED),
        ("月末低点", "3,900 元/吨", "反弹 3.31%", NAVY),
        ("到岸价月跌", "-21.6%", "折约 685 美元/吨", SLATE),
        ("开工负荷", "56.9%", "较月初 -4.86 个百分点", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "三段行情怎么来的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("第一段", "成本塌：原料环氧丙烷跌，成本支撑没了。"),
        ("第二段", "供应压：装置重启，下游按需采、不补库。"),
        ("第三段", "检修救：几家停车降负，现货一紧就反弹。"),
        ("12 月", "三条全往下：成本松、供应增、需求弱。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.168, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_一个月的三段")


def fig2():
    fig, ax = page(
        "一年没上过七成",
        "开工率长期低于七成，只有一个含义",
        source="来源：隆众资讯、卓创资讯、Claight 2026。",
        punch="都开就等于都不赚钱，但谁停车谁更亏。",
        foot="说明：开工负荷率为行业调研评估值，与实际产能利用率可能有偏差。")

    vbars(ax, [
        ("6 月\n检修集中", 55.0, GRAY),
        ("11 月\n降负检修", 56.9, NAVY),
        ("12 月初\n小幅回升", 62.1, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=80.0, label_size=8.2, value_size=12.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "四成以上的产能是停着的", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "装置建成难退出，停车也有成本，只要覆盖现金成本就会继续开。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_开工率与价格")


def fig3():
    fig, ax = page(
        "三块下游，一块都不给力",
        "稳而不增、弱、平",
        source="来源：隆众资讯 2026；行业开工率调研。",
        punch="需求没有消失，只是“不着急买”。",
        foot="说明：开工率为行业口径区间，随季节与检修计划波动。")

    columns(ax, [
        ("第一块", NAVY, "聚碳酸酯",
         "DMC 最大下游。\n\n开工率维持\n80%—83%。\n\n刚需稳定，\n但自己不赚钱。",
         "采购", "低库存、按需采、\n压价采。"),
        ("第二块", RED, "电解液溶剂",
         "这一年最疲软。\n\n受车市去库存、\n电池厂排产\n不及预期影响。\n\n拉动几乎停滞。",
         "状态", "刚需采购，\n无集中补库。"),
        ("第三块", GRAY, "传统溶剂",
         "跟房地产、\n基建挂钩。\n\n复苏缓慢。\n\n只维持\n基础刚需。",
         "特征", "淡季更淡，\n旺季不旺。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三块下游")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
