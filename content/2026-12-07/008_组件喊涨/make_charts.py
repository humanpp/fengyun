# -*- coding: utf-8 -*-
"""《三家组件厂同时喊涨价，成交价却一分没动》配套图表

事实口径（数字新能源 DBM 2026-12-07；SMM）：
  · TOPCon 报价 0.62—0.76，头部成交 0.67—0.74，二三线 0.62—0.68。
  · BC 头部成交 0.78—0.81；HJT 0.65—0.76。
  · 12 月组件排产 37—38GW，环比 -4.4%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "差的是那一毛钱",
        "组件价格对比（元/瓦）",
        source="来源：数字新能源 DataBM.com 2026-12-07。",
        punch="报价涨 1—2 分，成交一分没动。",
        foot="说明：取各区间上沿或代表值，不同客户差异较大。")

    hbars(ax, [
        ("BC 头部成交", 0.81, TEAL),
        ("TOPCon 报价上沿", 0.76, SLATE),
        ("TOPCon 头部成交", 0.74, NAVY),
        ("TOPCon 二三线成交", 0.68, RED),
    ], x_right=0.780, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{:.2f}", label_size=8.4, value_size=9.4, scale=0.81)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "三个价格层次", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("技术溢价", "BC 比 TOPCon 成交高 0.07 元，是能不能做的问题。"),
        ("报价与成交", "报价上沿 0.76，头部成交 0.74，中间 0.02 就是泡沫。"),
        ("二三线", "0.68 成交，比头部低 0.06，靠低价走货。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_报价与成交")


def fig2():
    fig, ax = page(
        "为什么涨不动",
        "需求退、库存涨、客户观望",
        source="来源：SMM 统计 2026-12-07；同花顺电新周报。",
        punch="上游库存不降，组件就没有涨价的底气。",
        foot="说明：库存与排产为统计口径的公开数据。")

    flow(ax, [
        ("并网收尾", "年末集中式\n冲刺结束", GRAY),
        ("招标缩量", "四季度新单\n明显减少", SLATE),
        ("库存连涨", "电池片库存\n三周累积", RED),
        ("成交不动", "客户观望\n压价延后", NAVY),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "12 月的三个数", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("组件排产", "37—38GW，环比 -4.4%，7 月以来首次明显下调。"),
        ("硅片库存", "28GW 左右，小幅上升。"),
        ("硅料价格", "指数 36.26 元/千克，头部挺价、成交很少。"),
        ("电池片", "库存连续第三周累积，价格继续下调。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_为什么涨不动")


def fig3():
    fig, ax = page(
        "三种企业，三种喊法",
        "同一轮涨价的不同含义",
        source="来源：数字新能源 2026-12-07；SMM 2026-12-07。",
        punch="只喊不成交的涨价，是止跌，不是反转。",
        foot="说明：三类企业为公开报价与成交信息归纳。")

    columns(ax, [
        ("高效头部", TEAL, "真溢价",
         "· BC 成交 0.78—0.81\n"
         "· 比 TOPCon 高 0.07\n"
         "· 订单仍然充足\n"
         "· 12 月排产持平\n"
         "· 效率门槛 23.5%",
         "关键", "别人做不出来\n价格站得住\n这叫技术溢价"),
        ("常规头部", NAVY, "试探涨",
         "· 报价上调 0.01—0.02\n"
         "· 限 700W 以上\n"
         "· 成交没跟\n"
         "· 以销定产\n"
         "· 目的是止跌",
         "关键", "喊给明年\n合同看\n不是真涨"),
        ("二三线", RED, "低价抢",
         "· 成交 0.62—0.68\n"
         "· 比头部低 0.06\n"
         "· 新入局 BC\n"
         "· 645—650W 报 0.73—0.75\n"
         "· 现金流吃紧",
         "关键", "先活下来\n再谈利润\n价格是武器"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三类企业")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
