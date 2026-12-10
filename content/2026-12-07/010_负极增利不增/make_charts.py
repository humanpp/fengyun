# -*- coding: utf-8 -*-
"""《负极卖了 19.9 万吨，利润少了 16.6%》配套图表

事实口径：
  · 尚太科技上半年销量 19.9 万吨、收入 45.1 亿元 +33.11%、净利 4 亿元 -16.6%。
  · 2026 年 10 月负极产量 37.93 万吨 +32.81%，产能利用率 81.38%。
  · 石墨化加工费：坩埚炉 9500—10500 元/吨、厢式炉 8500—9500 元/吨。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "卖得多，赚得少",
        "负极：销量、收入与利润",
        source="来源：尚太科技半年报；我的钢铁网 2026-12。",
        punch="销量涨三成，利润掉六分之一。",
        foot="说明：为 2026 年上半年口径。")

    kpi_row(ax, [
        ("负极销量", "19.9", "万吨（上半年）", NAVY),
        ("营业收入", "45.1", "亿元，同比 +33.11%", SLATE),
        ("归母净利", "4.0", "亿元，同比 -16.6%", RED),
        ("产能利用", "81.38%", "行业 10 月，环比 -1.95pct", GRAY),
    ], x0=0.050, y=0.560, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.235, 0.900, 0.240, LIGHT, face="white")
    ax.text(0.068, 0.442, "价格分三档，差三倍", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.424, 0.424], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("人造石墨低端", "19,000 元/吨，放量主要在这一档。"),
        ("人造石墨中端", "29,000 元/吨，主流产品。"),
        ("人造石墨高端", "59,000 元/吨，快充与高能量密度。"),
        ("石墨化加工费", "坩埚炉 9,500—10,500 元/吨，占中端售价约三分之一。"),
        ("10 月产量", "37.93 万吨，同比 +32.81%。"),
    ]
    y = 0.390
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.210, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.036

    save(fig, "图1_卖得多赚得少")


def fig2():
    fig, ax = page(
        "最贵的一步，是把碳烧成石墨",
        "人造石墨负极的工艺链",
        source="来源：行业调研 2026-12；我的钢铁网 2026-12。",
        punch="一吨中端负极，三分之一是烧电的钱。",
        foot="说明：石墨化温度与电耗为行业通行口径。")

    flow(ax, [
        ("石油焦", "针状焦、石油焦\n炼化副产品", GRAY),
        ("造粒整形", "粉碎、造粒\n决定颗粒结构", SLATE),
        ("石墨化", "2800℃ 以上\n电耗最大", RED),
        ("筛分成品", "除磁、筛分\n卖给电池厂", NAVY),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "为什么石墨化卡在电价上", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("温度", "要把碳加热到 2800℃ 以上，才能重排成石墨结构。"),
        ("选址", "产能集中在内蒙古、四川、云南、贵州，就为便宜电。"),
        ("加工费", "坩埚炉 9,500—10,500 元/吨，厢式炉 8,500—9,500。"),
        ("一体化", "自建石墨化，把代工费变成自己的成本。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_成本在哪")


def fig3():
    fig, ax = page(
        "三条活路，没有一条靠规模",
        "负极企业的三种选择",
        source="来源：企业公告；行业调研 2026-12。",
        punch="规模只能让你活下来，档次才决定利润。",
        foot="说明：三类路径可叠加，非互斥。")

    columns(ax, [
        ("一体化", NAVY, "成本最低",
         "· 自建石墨化\n"
         "· 有原料渠道\n"
         "· 电价拿得低\n"
         "· 客户认证在手\n"
         "· 价格战扛得住",
         "关键", "别人亏钱时\n它还能赚\n熬到最后"),
        ("高端产品", RED, "利润补充",
         "· 快充负极\n"
         "· 硅碳负极\n"
         "· 高能量密度\n"
         "· 售价 5 万以上\n"
         "· 但量小",
         "关键", "毛利率高\n撑不起盘子\n只能做加法"),
        ("海外产能", TEAL, "跟随客户",
         "· 欧洲美国要本地化\n"
         "· 价格高于国内\n"
         "· 投资大周期长\n"
         "· 认证门槛高\n"
         "· 客户绑定深",
         "关键", "赚的是\n「在当地」\n这三个字"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三类企业")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
