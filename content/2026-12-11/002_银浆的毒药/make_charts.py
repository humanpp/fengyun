# -*- coding: utf-8 -*-
"""《营收 148 亿净利 1200 万，银浆厂最怕银价涨》配套图表

事实口径：
  · 某银浆龙头营收 148 亿元、净利 1200 万元；光伏导电银浆占收入 98.07%。
  · 银价 2026-12-07 日盘 10,845 元/千克。
  · HJT 银浆成本可从 0.2 元/W 降至 0.05 元/W（东方日升测算）。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, vbars, columns)


def fig1():
    fig, ax = page(
        "一亿营收赚八十万",
        "一家银浆企业的四个数",
        source="来源：OFweek 太阳能光伏网 2026-12；非研新材料 2026-12-08。",
        punch="卖得越多，客户越有动力把你废掉。",
        foot="说明：单一年度净利受银价波动与套保安排影响，不代表长期盈利能力。")

    kpi_row(ax, [
        ("营业收入", "148 亿元", "光伏银浆占 98.07%", NAVY),
        ("净利润", "1200 万元", "净利率约 0.08%", RED),
        ("银价", "10,845 元", "每千克，12 月 7 日盘面", SLATE),
        ("HJT 银耗", "3.7 毫克", "每瓦，目标 2.0—2.5", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "两头都没有定价权", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("上游", "银粉是标准品、是大宗，基本没有谈价空间。"),
        ("下游", "客户是电池与组件巨头，同样没有谈判空间。"),
        ("中间", "赚的是加工费，而银价那部分随行就市，波动自己扛。"),
        ("一句话", "定价是加法：银价 + 加工费；利润只有后面那一项。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_一亿营收赚八十万")


def fig2():
    fig, ax = page(
        "三条路线",
        "客户正在怎么把银省掉",
        source="来源：非研新材料 2026-12-08；通威股份 2026 异质结大会公开演讲。",
        punch="最狠的一条不是减量，是取消。",
        foot="说明：各路线成本测算基于特定银价与产线条件，银价变化会改变结论。")

    columns(ax, [
        ("减量", SLATE, "细线化与 0BB",
         "栅线更细\n取消主栅\n印刷窗口收窄\n浆料还要用你的\n只是每片用得少",
         "减的是量", "配方门槛\n反而抬了"),
        ("降价", NAVY, "银包铜",
         "铜粉表面包银\n含银量从 60% 降到 15%\n同样一公斤浆更便宜\n加工费占比上升",
         "减的是价", "单价降幅\n小于含银降幅"),
        ("取消", RED, "电镀铜",
         "直接电镀铜栅线\n不用浆料、不用印刷\n不用烧结\n三道工序全免",
         "连浆料都不要了", "壁垒转到\n设备厂手里"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_三条路线")


def fig3():
    fig, ax = page(
        "银浆成本的下降",
        "HJT 电池每瓦银浆成本（元）",
        source="来源：东方日升测算，经三个皮匠报告 2026 引述。",
        punch="从 0.2 元降到 0.05 元，降幅 75%。",
        foot="说明：为特定路线与银价下的测算值，非全行业平均。")

    vbars(ax, [
        ("降银前", 0.20, SLATE),
        ("降银后", 0.05, RED),
    ], x0=0.160, base_y=0.385, max_h=0.275, width=0.140, gap=0.120,
        scale=0.20, label_size=9.0, value_size=13.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "降本的三个动作", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "0BB 取消主栅、银包铜用铜替代部分银、栅线细线化。三条一起上，才把 0.2 元压到 0.05 元；单靠一条，幅度有限。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_银浆成本的下降")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
