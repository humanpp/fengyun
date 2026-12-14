# -*- coding: utf-8 -*-
"""《门窗铝材两万五一吨，门窗厂三年不敢涨价》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "一吨铝，做多少窗",
        "型材占一樘窗成本四到五成",
        source="来源：大沥铝材网报价（2026-12）；行业出材率估算。",
        punch="它的成本，一半压在铝上。",
        foot="说明：出材率随断面与壁厚变化，断桥窗更费料。")

    kpi_row(ax, [
        ("穿条门窗料", "24,530 元", "每吨（12-01）", NAVY),
        ("注胶门窗料", "25,110 元", "每吨（11-30）", RED),
        ("年内高点", "26,030 元", "10-10", SLATE),
        ("出材率", "30—40 ㎡", "每吨型材", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "一樘窗的钱怎么分", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("型材", "40%—50%，一平方米约 600—800 元。"),
        ("玻璃", "中空、Low-E 差别大，通常两成以上。"),
        ("五金", "合页、执手、滑撑，按套算。"),
        ("人工与安装", "行业说法：三分产品，七分安装。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_一吨铝做多少窗")


def fig2():
    fig, ax = page(
        "价格走廊",
        "往上撞需求，往下撞成本",
        source="来源：大沥铝材网 2026 年 10—12 月注胶门窗料报价。",
        punch="走廊越窄，中间的厂越难受。",
        foot="说明：取每月代表性报价，非全样本均价。")

    vbars(ax, [
        ("10-10\n（元/吨）", 26.03, GRAY),
        ("11-17\n（元/吨）", 25.09, NAVY),
        ("11-30\n（元/吨）", 25.11, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=27.0, label_size=8.2, value_size=12.0, unit="")


    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "价格单位：千元/吨（26.03 即 26,030 元）", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "上不去因为下游不接，下不来因为铝锭与加工成本刚性。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_加工费才是命")


def fig3():
    fig, ax = page(
        "从高端到标配",
        "一个概念的生命周期",
        source="来源：行业公开资料 2026。",
        punch="一个技术一旦被全行业掌握，它就不再是卖点。",
        foot="说明：断桥指用隔热条把铝型材断开，阻断热桥。")

    columns(ax, [
        ("定价方式", NAVY, "铝锭 + 加工费",
         "铝锭价公开透明，\n跟着期货走。\n\n加工费才是\n企业赚的钱。\n\n挤压、氧化、喷涂、\n穿条、注胶。",
         "含义", "铝价涨近乎中性，\n加工费跌才要命。"),
        ("概念路径", RED, "断桥铝",
         "先是高端卖点。\n\n三年内全行业都会做。\n\n五年内变成标配。\n\n然后开始比价格。",
         "结果", "差异化落到\n系统与安装。"),
        ("真正门槛", TEAL, "系统窗",
         "型材、玻璃、\n五金、密封的匹配。\n\n加上安装与售后。\n\n最难标准化，\n也最难比价。",
         "能力", "承诺结果，\n而不是承诺参数。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_从高端到标配")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
