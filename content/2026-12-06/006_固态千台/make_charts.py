# -*- coding: utf-8 -*-
"""《固态电池 2027 年装车，全年只有一千台》配套图表

事实口径：
  · 磷酸铁锂主流 150—200Wh/kg；钠电 175Wh/kg；混合固液 350Wh/kg；全固态 400Wh/kg。
  · 2026 年混合固液出货预计 11.4GWh；2027 年全固态示范装车约一千台。
  · 硫化锂由 480 万元/吨降至 130 万元/吨。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "能量密度的四级台阶",
        "不同电池体系比能量（瓦时/千克）",
        source="来源：企业公开参数；行业蓝皮书 2026。",
        punch="400 瓦时/千克，是液态电池够不到的那一级。",
        foot="说明：铁锂与钠电为量产代表值，固液与全固态为企业公布值。")

    hbars(ax, [
        ("全固态（北汽极光）", 400, RED),
        ("混合固液（长安）", 350, NAVY),
        ("磷酸铁锂（主流）", 180, SLATE),
        ("钠离子（宁德钠新）", 175, TEAL),
    ], x_right=0.780, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{} Wh/kg", label_size=8.2, value_size=9.2, scale=400)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "同一个词，两种东西", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("混合固液", "2026 年出货 11.4GWh，已在批量上车。"),
        ("全固态", "2027 年示范装车约一千台，仅限旗舰。"),
        ("差距", "不是一年，是一整套工艺体系。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_能量密度阶梯")


def fig2():
    fig, ax = page(
        "四道坎，一道比一道硬",
        "全固态从实验室到量产要过什么",
        source="来源：北极星电力网 2026-12-04；财达证券研报 2026-12。",
        punch="能装车，不等于能卖车。",
        foot="说明：良率为假设算例，非具体产线数据。")

    flow(ax, [
        ("材料", "硫化锂怕水氧\n干燥房造价高", RED),
        ("界面", "固固接触\n膨胀就失效", NAVY),
        ("工艺", "干法电极\n等静压成型", SLATE),
        ("成本", "目标 1 元/瓦时\n现价远高于铁锂", TEAL),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "良率是怎么把成本放大的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("四道工序", "每道 95%，整包良率约 81%。"),
        ("每道 90%", "整包良率只剩 65%。"),
        ("成本倍数", "全固态要降到铁锂的 2.5 倍左右才够。"),
        ("时间", "高端先上，中端要等五年以上。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.175, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_四道坎")


def fig3():
    fig, ax = page(
        "三家时间表，三个量级",
        "2027 年装车的真实规模",
        source="来源：企业公开信息，经北极星电力网 2026-12-04 综合。",
        punch="一千台是采集数据，不是卖车。",
        foot="说明：企业规划，实际进度可能推迟。")

    columns(ax, [
        ("比亚迪", RED, "千台级",
         "· 坪山 2GWh 中试投产\n"
         "· 2027 年千台示范\n"
         "· 仅限仰望旗舰\n"
         "· 璧山 20GWh 量产线\n"
         "· 家用车短期不搭",
         "定位", "先证明能装\n再谈能卖\n不追求出货"),
        ("宁德时代", NAVY, "小批量",
         "· 1GWh 中试线建成\n"
         "· 2027 年小批量\n"
         "· 2030 年规模化\n"
         "· 硫化物路线\n"
         "· 产能口径谨慎",
         "定位", "跟着客户节奏\n不抢首发\n抢的是良率"),
        ("东风", TEAL, "五万辆",
         "· 2026 年底 100 辆示范\n"
         "· 2027 年目标 5 万辆\n"
         "· 自研 350Wh/kg\n"
         "· -30℃ 留存超 74%\n"
         "· 减重 30%",
         "定位", "数字最大\n口径最松\n要看交付"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三家时间表")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
