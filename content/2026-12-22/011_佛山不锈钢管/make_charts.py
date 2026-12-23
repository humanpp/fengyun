# -*- coding: utf-8 -*-
"""《佛山不锈钢管：工业管缺料不敢接单，装饰管暗降没人要》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "佛山不锈钢：两种管，两个方向",
        source="来源：上海钢联（2026-12-21）佛山市场报价与日评。",
        punch="有订单没料，和有料没订单，同时发生。",
        foot="说明：价格为含税报价，不同规格、品牌差异明显。")

    kpi_row(ax, [
        ("工业焊管 304", "14,400元", "无锡鸿蒙，周 +100", RED),
        ("304 冷轧", "13,950元", "佛山德龙，日 -150", NAVY),
        ("装饰管", "暗降", "佛山管企，跟涨难成交", TEAL),
        ("缺规格", "常规口径", "市场普遍缺货", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么同一市场两种温度", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("工业管", "缺料不敢接单，涨价惜售；缺的是常规口径坯料"),
        ("装饰管", "民用装修需求大幅下滑，跟涨难成交、只能暗降"),
        ("原料", "304 冷轧跌 100—150 元，盘面走弱拖累信心"),
        ("分化", "316L 涨 300 元，工业与高端稳，民用与普碳弱"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.130, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "304 冷轧",
        "佛山市场四家报价",
        source="来源：上海钢联（2026-12-21，佛山市场卷板晚评）。",
        punch="一天之内，主流资源集体下调 100 到 150。",
        foot="说明：单位元/吨，2.0mm 冷轧含税报价。")

    vbars(ax, [
        ("太钢", 14500, NAVY),
        ("甬金", 14300, TEAL),
        ("宏旺", 14100, SLATE),
        ("德龙", 13950, RED),
    ], x0=0.105, base_y=0.385, max_h=0.275, width=0.130, gap=0.090,
        scale=15000.0, label_size=8.0, value_size=10.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "12 月 21 日佛山 304 冷轧普跌，德龙 13,950 元一吨", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "装饰焊管报价稳、暗降多；工业焊管因缺料涨价惜售。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_佛山冷轧")


def fig3():
    fig, ax = page(
        "三层账",
        "不锈钢管这条链谁难受",
        source="来源：公开报道与机构报价整理。",
        punch="不是没订单，是订单和料错位。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("工业管厂", NAVY, "有单不敢接",
         "304 焊管涨\n100 元，缺料\n导致不敢接\n单、涨价惜\n售，库存充\n裕的企业按\n14,200—14,300\n元出货。",
         "缺料", "常规口径缺\n规格，不敢\n答应交期。"),
        ("装饰管厂", RED, "暗降没人要",
         "民用需求大\n幅下滑；跟\n涨难成交；\n管企暗降操\n作变多；卷\n料价格波动\n不稳。",
         "没单", "跌价也换不\n来量。"),
        ("原料与卷板", TEAL, "盘面走弱",
         "304 冷轧跌\n100—150 元；\n201 J2/J5 跌\n100 元；316L\n冷轧涨 300。\n贸易商让利\n换成交。",
         "分化", "工业与高端\n稳，民用与\n普碳弱。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
