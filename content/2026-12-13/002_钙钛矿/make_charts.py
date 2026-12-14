# -*- coding: utf-8 -*-
"""《钙钛矿实验室 27%，放大到一块板子只剩 20%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars, hbars)


def fig1():
    fig, ax = page(
        "三个数，一条曲线",
        "同一家企业、同一条路线、同一年",
        source="来源：该企业 2026-10-15 投资者关系活动记录，转引自 CCEDIA 2026。",
        punch="面积放大一千五百倍，效率掉 7.8 个百分点。",
        foot="说明：2.5×2.5 厘米、30×30 厘米、120×240 厘米三个平台。")

    vbars(ax, [
        ("手套箱\n2.5cm", 27.94, GRAY),
        ("实验线\n30cm", 21.39, NAVY),
        ("中试线\n120×240cm", 20.11, RED),
    ], x0=0.130, base_y=0.385, max_h=0.275, width=0.130, gap=0.100,
        scale=30.0, label_size=8.2, value_size=12.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "两次放大，掉的量完全不同", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "第一次放大掉 6.55 个百分点，第二次只掉 1.28——工艺窗口在收敛，但第一道台阶还没跨过去。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图1_三个数一条曲线")


def fig2():
    fig, ax = page(
        "良率这道门",
        "同一个行业，三种口径",
        source="来源：企业负责人 2026-09 公开发言；三个皮匠报告 2026。",
        punch="宣称 90% 以上的产线，不足 5 条。",
        foot="说明：80% 为公开发言口径，98% 多见于宣传表述，不可混用。")

    hbars(ax, [
        ("实际良率（公开）", 80, RED),
        ("2027 年目标", 90, NAVY),
        ("宣传口径（部分）", 98, GRAY),
    ], x_right=0.780, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}", label_size=8.6, value_size=9.4, scale=100.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "良率为什么这么要命", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("成本结构", "钙钛矿材料成本占比很低，成本由良率与设备折旧决定。"),
        ("杠杆", "良率每提 10 个百分点，单位成本降幅远超材料端优化。"),
        ("现实", "超 12 家初创企业因良率低于 85% 暂停扩张。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.168, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_良率这道门")


def fig3():
    fig, ax = page(
        "三道闸门",
        "成膜、良率、稳定性",
        source="来源：三个皮匠报告 2026；同花顺行业频道 2026-11-30。",
        punch="规划 161GW，有效产出只有几个 GW。",
        foot="说明：有效出货 200—400MW 对应有效产能 3—5GW。")

    columns(ax, [
        ("第一道", NAVY, "成膜均匀",
         "溶剂蒸发与\n基底温度场\n空间不均匀，\n形成浓度梯度。\n\n平方米级下，\n边缘效应与\n局部热点再放大。",
         "结果", "膜厚不均，\n直接变效率损失。"),
        ("第二道", RED, "良率",
         "产线贯通不等于\n产能兑现。\n\n宣称量产良率\n超 90% 的产线\n不足 5 条。\n\n单 GW 投资已降\n到 7—10 亿元。",
         "现实", "设备不缺，\n缺的是一次做对。"),
        ("第三道", TEAL, "稳定性",
         "加速测试 2,000\n小时保持 92%。\n\n户外连续 35 天\n无明显衰减。\n\n但部分早期项目\n一年后衰减 3%—5%。",
         "缺口", "加速测试不回答\n25 年能用多久。"),
    ], y=0.190, h=0.500, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三道闸门")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
