# -*- coding: utf-8 -*-
"""《橡胶涨到 9 年新高，轮胎厂涨价 5% 还补不上成本》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "天然橡胶的四个数",
        "2026 年的价格与成本",
        source="来源：财联社、中国金融信息网（2026-12-08）、华夏时报（2026）。",
        punch="上游一涨，下游只能硬扛。",
        foot="说明：价格为期货、现货及机构口径，成本占比为行业调研值。")

    kpi_row(ax, [
        ("期货高点", "2万元/吨", "9 月底至 10 月中突破", RED),
        ("价格纪录", "9年新高", "2011 年曾近 4 万元", NAVY),
        ("天胶占全钢胎成本", "35%-42%", "原料合计占总成本 70%+", TEAL),
        ("1—10 月进口", "-8%", "10 月同比 -17.1%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么轮胎厂涨不动价", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("供给", "印尼出口 -16.5%、越南 -12%、泰南树龄老化"),
        ("库存", "青岛保税区库存降至近年同期低位"),
        ("成本", "炭黑 +60%、合成胶 +37%、天胶 +27%"),
        ("结果", "轮胎涨 2%—5%，行业称难以覆盖成本"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.152, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "轮胎原料涨幅",
        "三样全在涨",
        source="来源：华夏时报（2026）、卓创资讯（2026）。",
        punch="不是只有橡胶贵。",
        foot="说明：同比涨幅口径，单位 %；炭黑与合成胶取公开报道数值。")

    vbars(ax, [
        ("炭黑\n（%）", 60, RED),
        ("合成胶\n（%）", 37.5, NAVY),
        ("天然橡胶\n（%）", 27, TEAL),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=66.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "10 月首周，国内全钢胎产线开工率只有 29.0%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条为同比涨幅，柱高按 66 归一；合成胶取 36%—39% 中值。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_原料涨幅")


def fig3():
    fig, ax = page(
        "三方账",
        "谁最没退路",
        source="来源：公开报道与行业资料整理。",
        punch="农产品一涨，下游没有一个能还手。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("胶农与产区", NAVY, "供给端收紧",
         "印尼树龄\n\n老化，越南\n\n割胶遇雨。\n\n泰国南部\n老树减产。\n\n厄尔尼诺\n\n还要持续\n到 2027 年 2 月。",
         "供给", "不是不想增产，\n是没胶可割。"),
        ("轮胎厂", RED, "涨价函自救",
         "60 余家\n发了 70 余份\n\n涨价函。\n\n主流涨 2%—5%，\n\n覆盖不了成本。\n\n小厂“做一条\n亏一条”。",
         "处境", "有订单，\n但做了亏。"),
        ("合成胶厂", TEAL, "替代也贵",
         "原料丁二烯\n跟原油走。\n\n合成胶\n涨 36%—39%。\n\n替代天胶\n\n省不了钱，\n还牺牲性能。",
         "替代", "不是不想替，\n是替不起。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三方账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
