# -*- coding: utf-8 -*-
"""《几毛钱的电容，换一个料号要重走 18 个月》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "四个关键数",
        "一颗几毛钱的东西，为什么赚得多",
        source="来源：三个皮匠报告《车载 MLCC》《电容产业》2026；OFweek 百科。",
        punch="不是材料贵，是换不掉。",
        foot="说明：认证周期存在 6—18 个月、12—18 个月、3—5 年三种口径。")

    kpi_row(ax, [
        ("单车用量", "1.8—2 万颗", "燃油车约 3,000 颗", NAVY),
        ("换料号认证", "12—18 个月", "还要走第二供应源", RED),
        ("车规毛利率", "35—45%", "消费级只 10—15%", TEAL),
        ("大陆厂商份额", "10.2%", "车规细分不足 5%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "认证在考什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("宽温", "零下 55 度到零上 125 度。"),
        ("湿热", "85 摄氏度、85% 湿度下连续 1,000 小时。"),
        ("振动", "模拟整车全生命周期的振动。"),
        ("关键", "不是出厂合格，是十五年里参数漂移还在范围内。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个关键数")


def fig2():
    fig, ax = page(
        "同样的东西，两倍的价",
        "消费级与车规级的三个差别",
        source="来源：三个皮匠报告《我国 MLCC 发展的现状分析》2026。",
        punch="门槛筛掉的不是能力，是「临时想供货」。",
        foot="说明：毛利率为行业区间，不同品类差异较大。")

    columns(ax, [
        ("消费级", SLATE, "10—15%",
         "毛利只有车规的\n三分之一到一半。\n\n认证门槛低，\n可替代的供应商多。\n\n价格由最低价\n决定。",
         "典型用途", "手机、家电、\n普通电子。"),
        ("车规级", RED, "35—45%",
         "认证 12—18 个月，\n还要过一级供应商\n与整车厂审厂。\n\n一旦进入，\n客户粘性与\n定价权显著更高。",
         "典型用途", "电控、域控制器、\nBMS 与 OBC。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.440)

    save(fig, "图2_消费级与车规")


def fig3():
    fig, ax = page(
        "集中度",
        "全球 MLCC 份额",
        source="来源：三个皮匠报告 2026；OFweek 百科。",
        punch="缺口开了，但产能追不上；产能上来，缺口可能已经过去。",
        foot="说明：份额为全球出货量口径，三家合计约 70%。")

    hbars(ax, [
        ("中国大陆厂商", 10.2, TEAL),
        ("三星电机", 22.9, NAVY),
        ("村田", 31.8, RED),
    ], x_right=0.780, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}", label_size=8.6, value_size=9.4, scale=35.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "三个周期叠在一起", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("认证", "12—18 个月，转单效应要 2—3 年兑现。"),
        ("扩产", "产线 18—24 个月，核心设备交期 1—2 年。"),
        ("涨价", "2026 年初现货最高涨 20%，合约价涨 15%—35%。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_集中度")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
