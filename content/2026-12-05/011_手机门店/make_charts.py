# -*- coding: utf-8 -*-
"""《手机店客流少了三成，经销商说别扩店别压货》配套图表

事实口径（网易/搜狐科技 2026-12；CINNO、Counterpoint 预测；小米三季报）：
  · 门店客流 -3 成；线上线五五开（原三七）。
  · 2026 全球手机 10.7 亿部 -14%；2027 再 -6%。
  · 小米 Q3 出货 -29.1%、ASP +39.8%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "三个数，讲完这个行业",
        "大盘在缩，份额在往线上走",
        source="来源：网易/搜狐科技 2026-12；CINNO Research、Counterpoint 预测。",
        punch="不是没人买手机，是「逛」的人没了。",
        foot="说明：客流降幅与线上线下结构为受访经销商口径，非全国统计。")

    kpi_row(ax, [
        ("门店客流", "-3成", "受访经销商观察", RED),
        ("2026 全球销量", "10.7亿", "部，同比 -14%", NAVY),
        ("线上占比", "五成", "三四年前仅三成", TEAL),
    ], x0=0.045, y=0.590, w_each=0.270, h=0.150, gap=0.030)

    card(ax, 0.045, 0.320, 0.900, 0.195, LIGHT, face="white")
    ax.text(0.068, 0.482, "进店的人少了，但进来的人更明白要什么", fontsize=8.6,
            color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.464, 0.464], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.424, "「没有自己想要的型号，宁愿不买」——靠话术成交的空间在消失。",
            fontsize=8.0, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "2027 年，全球出货量预计再降 6%。",
            fontsize=7.9, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_三个数")


def fig2():
    fig, ax = page(
        "为什么「逛」的人没了",
        "四条，一条比一條硬",
        source="来源：网易/搜狐科技 2026-12；CINNO Research。",
        punch="一台贵了一千块的手机，很难「顺便买」。",
        foot="说明：四条为定性归纳。")

    flow(ax, [
        ("换机变慢", "性能过剩\n三年不卡", SLATE),
        ("涨价抑制", "内存涨近 4 倍\n手机跟涨", RED),
        ("线上比价", "价格评价\n一目了然", NAVY),
        ("只等对的货", "不为「有货」\n妥协", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "一个很土的指标：多久跌破官方价", fontsize=8.6,
            color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("Mate60", "上市后半年内都还在溢价。"),
        ("Mate90", "上市 5 天，价格就跌破官方价。"),
        ("含义", "溢价是「想买的人比货多」，溢价消失说明需求不再拥挤。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.166, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_逛的人没了")


def fig3():
    fig, ax = page(
        "门店的三笔账",
        "固定成本遇上浮动客流",
        source="来源：经销商访谈，经网易/搜狐科技 2026-12 报道。",
        punch="「别扩店、别压货」——我不敢再赌了。",
        foot="说明：为受访经销商个案，不同城市差异较大。")

    columns(ax, [
        ("第一笔", RED, "房租",
         "· 不走，房东不降\n"
         "· 走了，房东降一倍\n"
         "· 位置装修是沉没成本\n"
         "· 越走不了越降不下来",
         "性质", "被套牢\n的结构"),
        ("第二笔", NAVY, "人工",
         "· 客流少三成\n"
         "· 店员不能减三成\n"
         "· 要守店、接待、售后\n"
         "· 单客成本上升",
         "性质", "固定成本\n遇上浮动客流"),
        ("第三笔", TEAL, "库存",
         "· 手机快速贬值\n"
         "· 压三个月跌两三百\n"
         "· 周转慢就亏\n"
         "· 第一反应是别压货",
         "性质", "时间就是\n成本"),
    ], y=0.355, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_门店的账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
