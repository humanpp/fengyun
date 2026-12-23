# -*- coding: utf-8 -*-
"""《光伏组件出口多了五成半，出口额只多了3%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "光伏组件：量增价跌",
        source="来源：上海钢联（2026-12-21）11 月进出口数据、12 月 21 日价格。",
        punch="卖得多了，钱没多收。",
        foot="说明：出口为海关统计口径，均价由金额除以数量推算。")

    kpi_row(ax, [
        ("11月出口量", "6,433万个", "同比 +54.93%", RED),
        ("11月出口额", "19.17亿美元", "同比 +3.21%", NAVY),
        ("出口均价", "29.8美元", "同比约 -33%", TEAL),
        ("12月排产", "38.18GW", "环比 -6.97%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "量涨价跌怎么来的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("冲量", "年底消化库存，排产降 6.97%，降价换出货"),
        ("海外", "欧洲淡季、渠道去库，客户压价、推迟下单"),
        ("国内", "2026 年国内装机预计 153.69GW，同比降约 51%"),
        ("全链", "硅片每片亏 0.19—0.34 元，电池片成交低于报价"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.120, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "量与额",
        "11 月组件出口同比增速",
        source="来源：上海钢联（2026-12-21）。",
        punch="量 +54.9%，额 +3.21%。",
        foot="说明：单位 %，海关统计口径，同比。")

    vbars(ax, [
        ("出口量\n（%）", 54.93, RED),
        ("出口额\n（%）", 3.21, SLATE),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.160, gap=0.170,
        scale=65.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "量增五成半、额只增 3%，出口均价同比跌约三分之一", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "出口均价 29.8 美元/个，环比看均价跌得更猛（约 -39%）。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_量与额")


def fig3():
    fig, ax = page(
        "三层账",
        "以价换量，谁在让利",
        source="来源：公开数据与机构报价整理。",
        punch="整条链一起让利，堆出出口的量。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("硅片与硅料", NAVY, "亏着卖",
         "N 型致密料 35\n元/千克；12 月\n硅料产出 8.1\n万吨。硅片\n183N 0.82 元/\n片，单片亏\n0.19 到 0.34\n元。",
         "让利", "减产匹配需\n求，价格寻\n底。"),
        ("电池与组件", RED, "薄到忽略",
         "电池片 183N\n0.263 元/瓦，\n成交低于报价；\n组件 0.71 元/\n瓦，实际成交\n仍有让利；12\n月排产 38.18\nGW。",
         "承压", "代工占比高，\n价格竞争激\n烈。"),
        ("海外客户", TEAL, "买便宜货",
         "11 月出口量\n同比 +54.9%，\n额只 +3.21%。\n欧洲淡季、渠\n道去库、压价\n推迟下单。国\n内装机腰斩。",
         "买方", "量能出去，\n利出不去。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
