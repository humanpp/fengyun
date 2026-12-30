# -*- coding: utf-8 -*-
"""《乙二醇涨到5820元，聚酯厂却提前放假了》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "聚酯链：原料涨、负荷降、订单短",
        source="来源：生意社（2026-12-25）、隆众资讯、华瑞信息。",
        punch="原料涨到 5,820 元，织造只开 47.15%。",
        foot="说明：乙二醇为 12 月 25 日现货价；其余为 12 月中旬口径。")

    kpi_row(ax, [
        ("乙二醇", "5,820 元", "元/吨，同比 +49.36%", RED),
        ("江浙织造开机率", "47.15%", "同比 -15.75 个百分点", NAVY),
        ("纺织订单覆盖天数", "5.65 天", "五年同期最低，去年 11.07 天", SLATE),
        ("涤纶长丝负荷", "70%", "2025 年同期约 90%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "成本在涨，订单在缩", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("原料", "乙二醇 5,820 元/吨（+1.60%，同比 +49.36%）；PTA 6,330 元/吨"),
        ("中游", "涤纶长丝负荷 70% 左右（2025 年约 90%）；聚酯负荷 76%（去年同期 91.5%）"),
        ("下游", "江浙织造开机率 47.15%、印染 46.81%、加弹 56%，同比均大降"),
        ("订单", "纺织企业订单平均覆盖 5.65 天（去年同期 11.07 天）；放假提前 15—20 天"),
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
        "开工率",
        "聚酯链主要环节开工率/负荷率（%）",
        source="来源：隆众资讯、华瑞信息、生意社（2026-12）。",
        punch="织造不到一半，长丝七成，聚酯七成六。",
        foot="说明：不同机构口径与统计时点略有差异。")

    vbars(ax, [
        ("织造", 47.15, RED),
        ("印染", 46.81, RED),
        ("加弹", 56.0, SLATE),
        ("长丝", 70.0, NAVY),
        ("聚酯", 76.0, TEAL),
    ], x0=0.070, base_y=0.385, max_h=0.275, width=0.140, gap=0.050,
        scale=80.0, label_size=8.0, value_size=10.4, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "江浙织造 47.15%（同比 -15.75 个百分点）、印染 46.81%（-15.25）、加弹 56%（-23）",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "长丝负荷约 70%（2025 年约 90%）；聚酯负荷 76%（去年同期 91.5%）。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_开工率")


def fig3():
    fig, ax = page(
        "三层账",
        "上游、中游、下游：谁在涨、谁在降、谁放假",
        source="来源：生意社、隆众资讯、华瑞信息（2026-12）。",
        punch="上游在涨，中游降负荷，下游提前放假。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("上游", NAVY, "5,820 元",
         "乙二醇 5,820\n元/吨（+1.60%\n同比 +49.36%）；\nPTA 6,330\n元/吨（-0.13%）；\n涤纶长丝报价\n8,940 元/吨\n持平；布伦特\n原油年初以来\n涨约 48%。",
         "同比 +49%", "成本被推高"),
        ("中游", RED, "70%",
         "涤纶长丝负荷\n约 70%（2025\n年约 90%）；\n聚酯负荷 76%\n（去年同期\n91.5%）；\n节前让利促销、\n送量返利；\n库存中高位。",
         "负荷 70%", "让利去库存"),
        ("下游", TEAL, "5.65 天",
         "织造开机率\n47.15%（同比\n-15.75pct）；\n印染 46.81%\n（-15.25pct）；\n加弹 56%\n（-23pct）；\n订单 5.65 天；\n放假提前\n15—20 天。",
         "订单 5.65 天", "提前放假"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
