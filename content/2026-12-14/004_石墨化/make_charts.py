# -*- coding: utf-8 -*-
"""《石墨化一度电一毛钱，决定负极厂能不能活》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "一道工序的账",
        "电费六成，单吨一万度",
        source="来源：北极星电力网 2026-10-14；行业调研。",
        punch="这道工序不复杂，但它极其耗电。",
        foot="说明：单吨耗电为情景测算值，不同炉型与产品差异较大。")

    kpi_row(ax, [
        ("石墨化占负极成本", "40%—50%", "高端接近 47.9%", NAVY),
        ("电费占石墨化成本", "60%", "最大的一块", RED),
        ("单吨耗电", "1 万度", "情景测算", SLATE),
        ("电价降 0.1 元", "省 1,000 元/吨", "这是选址的起点", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么必须烧到 2500 度", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("原料", "石油焦、针状焦，常温下是乱层结构。"),
        ("高温", "2500℃ 以上，碳原子重排成规整石墨层。"),
        ("目的", "层间能插锂，电池才充得进去、放得出来。"),
        ("代价", "升温降温都不能快，快了开裂；电和时间都是钱。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_一道工序的账")


def fig2():
    fig, ax = page(
        "电价差一毛，两亿",
        "20 万吨产能的成本差",
        source="来源：行业测算 2026。",
        punch="这不是产业升级，这是成本迁徙。",
        foot="说明：按单吨耗电 1 万度、年加工 20 万吨测算。")

    hbars(ax, [
        ("电价 0.30 元/度（单吨）", 3000, NAVY),
        ("电价 0.40 元/度（单吨）", 4000, SLATE),
        ("电价 0.50 元/度（单吨）", 5000, RED),
    ], x_right=0.760, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{} 元", label_size=8.4, value_size=9.4, scale=5500.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.418, "一毛钱的电价，20 万吨就是 2 亿元", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "石墨化单吨电费约 3,000—5,000 元，是负极成本里最刚性的一段。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "所以负极产能往内蒙古、云贵走，华东华南的高电价项目越来越少。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_电价与成本")


def fig3():
    fig, ax = page(
        "为什么扎堆内蒙古",
        "166 万吨的本质是置换，不是扩产",
        source="来源：鑫椤资讯 2026-11-25；隆众资讯；高工锂电。",
        punch="全国产能不缺，缺的是低成本的一体化产能。",
        foot="说明：166.5 万吨为 2026 年内蒙古新建、开工及备案项目合计。")

    columns(ax, [
        ("缺口", RED, "30—40 万吨",
         "成品产能\n450—500 万吨。\n\n配套石墨化\n420—460 万吨。\n\n缺口把代工费\n抬到 1 万元以上。",
         "后果", "外协比例\n被迫超 30%。"),
        ("应对", NAVY, "一体化",
         "头部企业自己\n建石墨化。\n\n把这道工序的\n利润留在体内。\n\n项目集中落地\n内蒙古。",
         "本质", "不是扩产，\n是置换。"),
        ("新变量", TEAL, "电力市场化",
         "峰谷价差拉大，\n绿电有溢价。\n\n低电价从\n“静态区位”\n变成“运营能力”。",
         "能力", "谁管得住\n用电曲线。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_为什么扎堆")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
