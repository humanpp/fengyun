# -*- coding: utf-8 -*-
"""《复合铜箔省掉一半铜，成本却跟传统铜箔打平》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars, vbars)


def fig1():
    fig, ax = page(
        "三笔账",
        "省的是材料，赔的是制造",
        source="来源：三个皮匠报告《复合铜箔》2026；财信证券。",
        punch="一涨一落，最后正好打平——这才是这门生意的真面目。",
        foot="说明：总成本为含设备与厂房折旧口径，单位平方米。")

    hbars(ax, [
        ("传统铜箔制造成本", 0.31, GRAY),
        ("复合铜箔制造成本", 2.83, RED),
    ], x_right=0.800, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}", label_size=8.6, value_size=9.4, scale=2.83)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "总成本打平：3.97 对 4.10 元/平方米", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("省下来", "铜用量降一半以上，重量降 50%—80%，能量密度提升 5%—10%。"),
        ("涨上去", "设备成本占生产总成本约 50%，是整条链投资强度最高的一环。"),
        ("临界点", "铜价每涨一个百分点，它的成本优势就多一个百分点。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.168, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_三笔账")


def fig2():
    fig, ax = page(
        "良率五年，从 50% 到 92%",
        "这条曲线决定它能不能赢",
        source="来源：搜狐新闻《复合铜箔卡了五年》2026；三个皮匠报告 2026。",
        punch="良率不到 95%，前面算的所有成本账都是纸面上的。",
        foot="说明：良率分规格与连续量产/试产口径，差异较大。")

    vbars(ax, [
        ("早期行业平均", 55, GRAY),
        ("现在行业平均", 75, NAVY),
        ("头部企业", 90, TEAL),
        ("最好水平", 92, RED),
    ], x0=0.130, base_y=0.385, max_h=0.275, width=0.120, gap=0.085,
        scale=95.0, label_size=8.4, value_size=11.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "95% 是那道线", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "良率做到 95% 以上，成本还能再降 20%—30%；不到这条线，成本优势只是纸面上的。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_良率五年")


def fig3():
    fig, ax = page(
        "设备在降，售价也在降",
        "两条曲线一起走，说明进入拼成本阶段",
        source="来源：环球老虎财经 2026；三个皮匠报告 2026。",
        punch="门槛在降，溢价在消失，最后剩下良率最高的几家。",
        foot="说明：设备投资为两步法口径。")

    kpi_row(ax, [
        ("设备投资", "1.2—1.8 → 0.6", "亿元/吉瓦时，降超 60%", NAVY),
        ("2025 售价", "22.5 元", "每平方米，同比 −32%", RED),
        ("2026 预计", "16—18 元", "每平方米", SLATE),
        ("回本门槛", "95% 良率", "到线才降本 20—30%", TEAL),
    ], x0=0.050, y=0.640, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.290, LIGHT, face="white")
    ax.text(0.068, 0.562, "三道关，都在产线上", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.544, 0.544], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("附着力", "早期样品用手能撕裂、留铜粉；现在抗拉强度接近 400 兆帕。"),
        ("过流", "两侧铜层各约 1 微米，快充易击穿；现已通过 5C 大电流循环。"),
        ("焊接", "中间绝缘，须加一道超声波滚焊——这是量产的硬前提。"),
        ("基膜", "PET 会在电解液里降解；PP 耐腐蚀但表面能低，要做改性。"),
    ]
    y = 0.512
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.6, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.048

    save(fig, "图3_良率与成本")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
