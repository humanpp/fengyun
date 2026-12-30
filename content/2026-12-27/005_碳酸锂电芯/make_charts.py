# -*- coding: utf-8 -*-
"""《碳酸锂两周涨5800元，储能电芯却跌到0.34元》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "碳酸锂与四类电芯：一个涨、三个跌",
        source="来源：国信证券（2026-12-26 锂电产业链双周报）。",
        punch="上游涨 5,800 元，电芯还在跌。",
        foot="说明：碳酸锂为 12 月 25 日价格；电芯为较两周前变动。")

    kpi_row(ax, [
        ("碳酸锂", "9.14 万元", "元/吨，较两周前 +0.58 万元", RED),
        ("铁锂动力电芯", "0.334 元", "元/Wh，较两周前 -0.002 元", NAVY),
        ("储能 314Ah 电芯", "0.340 元", "元/Wh，较两周前 -0.006 元", SLATE),
        ("方形三元动力电芯", "0.540 元", "元/Wh，较两周前持平", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "上游、正极、电芯的方向不一致", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("上游", "碳酸锂 9.14 万元/吨，两周 +0.58 万元；期货 12 月 24 日收 86,680 元/吨"),
        ("正极", "磷酸铁锂、三元正极报价上涨；六氟磷酸锂、电解液、负极报价下跌"),
        ("电芯", "铁锂动力 0.334、储能 100Ah 0.383、储能 314Ah 0.340，均较两周前下跌"),
        ("库存", "碳酸锂周度总库存 87,130 吨，环比 -1,590 吨，续创年内新低"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "电芯报价",
        "四类电芯报价（元/Wh）",
        source="来源：国信证券（2026-12-26 锂电产业链双周报）。",
        punch="储能电芯 0.34 元，铁锂动力 0.334 元。",
        foot="说明：为行业报价，实际成交按容量、批量与账期存在差异。")

    vbars(ax, [
        ("方形三元", 0.540, NAVY),
        ("储能 100Ah", 0.383, SLATE),
        ("储能 314Ah", 0.340, RED),
        ("铁锂动力", 0.334, TEAL),
    ], x0=0.090, base_y=0.385, max_h=0.275, width=0.150, gap=0.080,
        scale=0.6, label_size=8.2, value_size=10.6, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "较两周前：方形三元持平；铁锂动力 -0.002；储能 100Ah -0.010；储能 314Ah -0.006（元/Wh）",
            fontsize=7.9, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "同期碳酸锂 9.14 万元/吨，较两周前上涨 0.58 万元/吨；正极报价上涨。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_电芯报价")


def fig3():
    fig, ax = page(
        "三层账",
        "上游、中游、材料：谁在涨、谁在跌",
        source="来源：国信证券（2026-12-26）、我的钢铁网（2026-12-24）。",
        punch="上游涨、电芯跌，中间那层自己扛。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("上游", NAVY, "9.14 万元",
         "碳酸锂 9.14\n万元/吨，两周\n+0.58 万元；\n期货 12 月 24\n日收 86,680\n元/吨，跌\n4.52%；周度\n总库存 87,130\n吨、续创年内\n新低；津巴布韦\n2027 年起禁\n锂精矿出口。",
         "两周 +5800", "供给有扰动"),
        ("中游", RED, "全线下调",
         "方形三元\n0.540 元/Wh\n持平；铁锂\n动力 0.334\n（-0.002）；\n储能 100Ah\n0.383（-0.010）；\n储能 314Ah\n0.340（-0.006）；\n上游涨、电芯\n仍降。",
         "三项在跌", "两头受挤"),
        ("材料", TEAL, "一涨一跌",
         "磷酸铁锂、三元\n正极报价上涨；\n六氟磷酸锂、\n电解液、负极\n报价下跌；\n隔膜报价稳定；\n电池厂在中间\n接成本，下游\n车企与储能\n系统厂压价。",
         "一涨一跌", "成本转不动"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
