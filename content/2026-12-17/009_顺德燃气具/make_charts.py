# -*- coding: utf-8 -*-
"""《一台燃气热水器：国内掉了 16%，出口撑起了另一半》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "营收掉一成，利润掉八成",
        "2026 年上半年的一份厨卫半年报",
        source="来源：公司 2026 年半年报（南方日报 2026）。",
        punch="营收只掉 10%，利润掉了 84%，落差全在毛利率。",
        foot="说明：净利降幅含汇兑、基数等非经营性因素。")

    kpi_row(ax, [
        ("营业收入", "36.61 亿元", "同比 −10.34%", NAVY),
        ("归母净利", "6,145 万元", "同比 −83.78%", RED),
        ("国内收入", "−16.64%", "上半年", SLATE),
        ("出口占比", "46.31%", "出口收入 16.96 亿元", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么利润掉得比收入多", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("毛利率", "厨电毛利率 9.01%，同比下降 13.95 个百分点"),
        ("产品", "厨电收入 −9.51%，生活热水收入 −11.44%"),
        ("市场", "上半年国内厨卫零售额 696 亿元，同比 −10.7%"),
        ("原因", "补贴透支需求、渠道内卷、铜钢塑料在涨"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "出口三年涨六成",
        "国内下行的三年，出口每年两位数",
        source="来源：三个皮匠报告《燃气热水器行业分析》（2026）。",
        punch="不是把卖不动的运出去，是按海外需求重做产品。",
        foot="说明：为某企业出口销售收入，单位亿元。")

    vbars(ax, [
        ("2023 年\n（亿元）", 18.83, SLATE),
        ("2024 年\n（亿元）", 26.63, NAVY),
        ("2025 年\n（亿元）", 30.11, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=35.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "2024 年同比 +41.43%，2025 年 +13.08%，三年累计增长近 60%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位亿元，为某企业出口收入口径；柱高按 35 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_出口曲线")


def fig3():
    fig, ax = page(
        "出海三步",
        "产能、设计、品类",
        source="来源：公开报道整理（2026）。",
        punch="出口稳住不是运气，是五年前就开始布的局。",
        foot="说明：为某企业公开信息整理，不代表行业所有企业。")

    columns(ax, [
        ("产能", NAVY, "两处基地",
         "泰国一二期\n\n投产、三期奠基，\n规划年产\n250 万台。\n\n埃及基地投资\n超 1,200 万美元，\n年产 50 万台整机。",
         "作用", "就近供货，\n绕开关税。"),
        ("设计", RED, "泰国设计中心",
         "2026 年 4 月揭牌，\n\n定位海外核心\n设计平台与\n东南亚区域\n设计总部。\n\n从制造出海\n到设计出海。",
         "转折", "产品定义\n在当地做。"),
        ("品类", TEAL, "多品类矩阵",
         "便携取暖器\n\n北美市占率\n超 40%。\n\n烤炉、热泵、\n采暖炉落地，\n\n季节互补。",
         "意义", "不押单一\n品类周期。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_出海三步")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
