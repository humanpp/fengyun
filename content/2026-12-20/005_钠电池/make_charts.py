# -*- coding: utf-8 -*-
"""《钠电池拿下3年60GWh长单，这回不只是备胎》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "钠电池第一次按年排产",
        source="来源：长江有色金属网（2026-12-16）、上海有色网（2026-12）。",
        punch="从试试看，到按年排产。",
        foot="说明：60GWh 为三年约定总量，按年度订单分批执行。")

    kpi_row(ax, [
        ("三年约定", "60GWh", "年均 20GWh 钠电", RED),
        ("宁德时代钠电", "已发运", "储能系统批量下线", NAVY),
        ("碳酸锂现货", "8.85万", "12 月中旬，元/吨", TEAL),
        ("硬碳负极", "3.5万", "年初约 6 万元/吨", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么先从储能和港口落地", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("储能场景", "算的是每度电造价和循环次数，体积大点没关系"),
        ("港口场景", "全天候连轴转，要扛、能充、不出事"),
        ("钠电长处", "低温掉得慢、热失控风险低、原料不靠进口"),
        ("钠电短处", "能量密度低，乘用车要跑远，暂时还离不开锂电"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.152, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "硬碳的账",
        "钠电成本线往哪走",
        source="来源：行业报价（2026 年）与公开报道。",
        punch="硬碳不降，钠电就永远比铁锂贵。",
        foot="说明：单位万元/吨，为行业报价口径。")

    vbars(ax, [
        ("硬碳年初\n（万元/吨）", 6.0, SLATE),
        ("硬碳现在\n（万元/吨）", 3.5, TEAL),
        ("碳酸锂现在\n（万元/吨）", 8.85, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.140, gap=0.105,
        scale=10.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "硬碳从 6 万降到 3.5 万，钠电多出来的那道工序便宜了四成", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "锂价回落到 8.85 万，钠电的价格优势被压缩，卖点变成不看锂的脸色。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_硬碳的账")


def fig3():
    fig, ax = page(
        "三层账",
        "钠电这条链谁先动",
        source="来源：公开报道与行业资料整理。",
        punch="订单托底，材料厂才敢扩产。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("上游材料", NAVY, "硬碳先降",
         "硬碳从 6 万\n\n降到 3.5 万。\n\n正极两条路：\n\n聚阴离子做\n\n储能，层状\n\n做动力。\n",
         "降本", "材料不降\n电池难降。"),
        ("电池厂", RED, "按年排产",
         "三年 60GWh\n\n约定落地，\n\n首批储能系\n\n统已发运。\n\n产线敢开，\n\n材料敢扩。\n",
         "订单", "从示范到\n商用分水岭。"),
        ("应用端", TEAL, "储能先行",
         "电站看每度\n\n电造价与循\n\n环次数。港\n\n口看全天候\n\n连轴转，不\n\n看能量密度。\n",
         "场景", "能容忍缺\n点的先落地。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
