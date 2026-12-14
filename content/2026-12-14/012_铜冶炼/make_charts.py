# -*- coding: utf-8 -*-
"""《加工费跌成负 200 美元，铜冶炼厂靠硫酸活着》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "TC 掉到负数",
        "炼一吨铜，先亏一笔",
        source="来源：SMM、Argus 评估（2026-12-04）；新华财经 2026-12-10。",
        punch="矿比冶炼产能稀缺得多，谁有矿谁说了算。",
        foot="说明：TC 为铜精矿粗炼费口径，实际结算还含 RC 与计价条款。")

    kpi_row(ax, [
        ("SMM 进口指数", "−199.72", "美元/干吨", RED),
        ("Argus 现货", "−247.20", "美元/干吨", NAVY),
        ("2026 长协基准", "0 美元", "首次归零", SLATE),
        ("2027 预期", "−50—−150", "可能首次转负", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么是负的：矿紧冶松", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("矿端", "2026 年全球硫化铜精矿增量约 25 万金属吨，增速 1.3%。"),
        ("冶炼端", "国内新增粗炼产能带来的精矿需求增量约 80 万金属吨。"),
        ("错配", "冶炼需求增量是全球矿端增量的三倍。"),
        ("结果", "TC 只能往下掉，一直掉到负数。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.155, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_TC掉到负数")


def fig2():
    fig, ax = page(
        "以副养主",
        "硫酸的毛利超过了阴极铜",
        source="来源：国信证券测算 2026 年上半年；新华财经。",
        punch="这不是解药，是止痛药。",
        foot="说明：为特定企业上半年测算，不同企业副产品结构差异较大。")

    hbars(ax, [
        ("硫酸业务毛利（亿元）", 25.0, RED),
        ("阴极铜毛利（亿元）", 16.0, NAVY),
        ("硫酸高位（元/吨）", 20.0, TEAL),
    ], x_right=0.780, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}", label_size=8.2, value_size=9.2, scale=28.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.418, "第三行单位不同：硫酸高位为 2,000 元/吨，按 20 计", fontsize=8.2, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "7 月以来硫酸从近 2,000 元/吨回落到 1,200 元/吨，缓冲空间收窄。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "10 月冶炼每吨铜亏损可能扩大到 5,000 元以上。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_以副养主")


def fig3():
    fig, ax = page(
        "利润流向矿端",
        "你靠副产品赚的钱，会被上游拿走",
        source="来源：行业访谈与公开报道 2026。",
        punch="加工型企业没有定价权，利润上限由上游决定。",
        foot="说明：机制描述为行业通行现象，不代表具体合同条款。")

    columns(ax, [
        ("机制", RED, "此起彼伏",
         "硫酸涨价 →\n副产物收入增加。\n\n冶炼厂能承受\n更低的 TC。\n\n矿方就有理由\n压低 TC。",
         "结果", "超额利润\n被收走。"),
        ("现状", NAVY, "减产滞后",
         "11 月电解铜\n产量回落。\n\n部分厂压缩投料、\n提前检修。\n\n但停产成本高、\n长协还在执行。",
         "结果", "明明在亏，\n产量下不来。"),
        ("未来", TEAL, "下限保护",
         "新结构：锁量 +\n指数挂钩 +\n保底下限。\n\n防止冶炼厂\n破产式亏损。",
         "含义", "让对方\n活下去。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_利润流向矿端")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
