# -*- coding: utf-8 -*-
"""《纯苯一年涨53%，下游ABS每吨还倒亏466元》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "芳烃链 2026-12-29：价格与利润",
        source="来源：生意社、期货日报（2026-12-29）。",
        punch="价格全涨，ABS 每吨还亏 466 元。",
        foot="说明：价格为生意社现货口径，利润为机构测算。")

    kpi_row(ax, [
        ("纯苯", "8077.5 元/吨", "同比 +53.31%", RED),
        ("苯乙烯", "9070 元/吨", "同比 +34.81%", NAVY),
        ("ABS", "12400 元/吨", "同比 +51.22%", TEAL),
        ("ABS 每吨利润", "-466 元", "原料涨、售价传不下去", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "纯苯为什么涨：不是油带的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("油价", "WTI 收 79.89 美元、日跌 1.29%，成本没推着涨"),
        ("库存", "纯苯港口库存仅 3.60 万吨，处在低位"),
        ("外盘", "CFR 中国加工费 169 美元，美韩价差拉大，货源往高价区走"),
        ("下游", "己内酰胺 71%、苯酚 82.58%，刚需采购托着纯苯"),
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
        "下游开工",
        "纯苯下游行业开工率（%）",
        source="来源：期货日报（2026-12-29）。",
        punch="苯胺 76% 最旺，ABS 只有 52%。",
        foot="说明：周度开工率口径，不同机构略有差异。")

    vbars(ax, [
        ("苯胺", 76.38, RED),
        ("己内酰胺", 71.07, NAVY),
        ("己二酸", 58.90, TEAL),
        ("ABS", 52.20, SLATE),
    ], x0=0.080, base_y=0.385, max_h=0.275, width=0.150, gap=0.080,
        scale=100.0, label_size=7.4, value_size=10.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "利润：苯胺 +1901、己内酰胺 +262、ABS -466、己二酸 -1270（元/吨）",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "开工越高、利润越好；ABS 开工只有 52%，成品库存压力大。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_下游开工")


def fig3():
    fig, ax = page(
        "三层账",
        "芳烃这条链：纯苯、苯乙烯/ABS、终端",
        source="来源：公开资料（2026-12）。",
        punch="上游拿走利润，中游扛成本，终端不接货。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("纯苯", NAVY, "供给紧",
         "8077.5 元/吨、\n同比 +53%；\n港口库存\n3.6 万吨；\nCFR 加工费\n169 美元；\n下游刚需\n采购；\n外盘紧、\n货源偏紧。",
         "卡点", "库存低"),
        ("苯乙烯/ABS", RED, "两头受挤",
         "苯乙烯\n9070 元；\n与纯苯价差\n1465 元、\n收窄 245 元；\nABS 12400 元，\n利润 -466 元；\n开工率只有\n52.2%；\n产成品\n库存高。",
         "卡点", "传不下去"),
        ("终端", TEAL, "按需采购",
         "家电外壳、\n汽车内饰、\n玩具、板材；\n2026 下半年\n终端需求\n偏弱；\n按需采购、\n不备库；\nABS 减产\n保价。",
         "结果", "需求偏弱"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
