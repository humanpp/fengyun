# -*- coding: utf-8 -*-
"""《电炉钢每吨亏25元，谷电还赚89元，废钢堆到573万吨》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "四个数",
        "同一个电炉，两本账",
        source="来源：我的钢铁网（2026-12-22）。",
        punch="平电亏 25 元，谷电赚 89 元；开哪一班，全看电表。",
        foot="说明：76 家独立电弧炉建筑钢材钢厂调研口径。")

    kpi_row(ax, [
        ("平均成本", "3,249 元/吨", "76 家独立电弧炉厂", SLATE),
        ("平均利润", "-25 元/吨", "峰、平、谷电综合", RED),
        ("谷电利润", "+89 元/吨", "只留谷电时段生产", TEAL),
        ("废钢库存", "573.78 万吨", "300 家钢厂，年内新高", NAVY),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "电炉厂为什么亏着还开", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("挑时段", "平电时段关掉，只保留谷电时段，赚 89 元一吨"),
        ("库存高", "废钢堆到 573.78 万吨，日耗 53.68 万吨，周转 9.3 天"),
        ("价格弱", "螺纹均价 3,208 元，周表需 175.12 万吨、再降 4.07 万吨"),
        ("冬储冷", "辽宁计划量降 72%，超六成贸易商零冬储"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "电炉的两头",
        "废钢与钢材：价格在同一条窄带里",
        source="来源：我的钢铁网（2026-12-22）。",
        punch="废钢不涨、螺纹不涨，利润只剩电量。",
        foot="说明：单位元/吨；废钢为重废均价，钢材为螺纹均价与期货主力。")

    hbars(ax, [
        ("重废均价", 1903, NAVY),
        ("螺纹期货主力", 2948, TEAL),
        ("螺纹现货均价", 3208, RED),
        ("电炉平均成本", 3249, SLATE),
    ], x_right=0.850, y_top=0.740, step=0.076, bar_h=0.058,
        scale=3900, value_fmt="{:,.0f}", label_size=8.2, value_size=8.6)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.417, "价格和成本，贴得很近", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    rows = [
        ("成本线", "电炉平均成本 3,249 元，螺纹均价 3,208 元，差 41 元"),
        ("库存线", "废钢库存 573.78 万吨、周转 9.3 天，日到货少于日耗"),
        ("需求线", "螺纹周表需 175.12 万吨、产量 173.18 万吨，双降"),
    ]
    y = 0.372
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.6, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.036

    save(fig, "图2_废钢与电炉")


def fig3():
    fig, ax = page(
        "三层账",
        "谁在撑，谁在挑时段",
        source="来源：我的钢铁网（2026-12-22）、公开行业信息。",
        punch="长流程撑产量，短流程挑时段。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("电炉厂", NAVY, "挑时段开",
         "平均成本 3,249\n元，平均利润 -25\n元，谷电利润 +89\n元；开工率 68.42%\n、产能利用率\n58.63%；亏着还开，\n是因为谷电还赚。",
         "灵活", "开停快，议价\n权也弱。"),
        ("长流程", RED, "撑着产量",
         "唐山钢坯完全成本\n（不含税）3,042\n元、直接成本\n2,842 元；迁安普\n方坯出厂 2,780\n元；高炉减产代价\n大，只能按需补库。",
         "硬撑", "成本线贴着售\n价。"),
        ("废钢与贸易", TEAL, "货堆着",
         "重废均价 1,903\n元，只涨 1 元；库\n存 573.78 万吨创\n年内新高；辽宁冬\n储计划量降 72%，\n超六成零冬储。",
         "观望", "没人愿意压货\n过年。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
