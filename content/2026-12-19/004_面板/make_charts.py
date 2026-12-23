# -*- coding: utf-8 -*-
"""《电视卖不动，面板却涨了 5 美元：成本把价格顶上去了》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "面板的四个数",
        "2026 年 12 月的涨价与背景",
        source="来源：洛图科技（2026）、21 世纪经济报道（2026-12-10）。",
        punch="卖不动还涨价，因为成本先涨了。",
        foot="说明：涨幅为尺寸分档的月度口径，出货为全年预测值。")

    kpi_row(ax, [
        ("大尺寸涨幅", "2-5美元", "55—85 寸，12 月", RED),
        ("Q4 物料成本", "+4%-8%", "环比上升", NAVY),
        ("中国电视出货", "3036万台", "2026 年全年", TEAL),
        ("同比", "-7.7%", "至少 17 年新低", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么面板会在这时候涨价", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("需求", "整机出货 2.05 亿台微跌，中国创 17 年新低"),
        ("成本", "玻璃基板、PCB、驱动板、存储四样同时涨"),
        ("供给", "面板厂把稼动率压到 80% 上下，主动控产"),
        ("结果", "55 寸以上补涨 2—5 美元，小尺寸仍持平"),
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
        "四季度物料涨幅",
        "三样同时在涨",
        source="来源：21 世纪经济报道（2026-12-10）转引产业链数据。",
        punch="驱动板涨近三成，面板只涨几美元。",
        foot="说明：取区间中值，单位 %；存储与电容亦有涨价，未单列。")

    vbars(ax, [
        ("驱动电路板\n（%）", 28, RED),
        ("PCB\n（%）", 18, NAVY),
        ("玻璃基板\n（%）", 13, TEAL),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=32.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "四季度面板平均总成本环比上升 4%—8%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条取区间中值（28%/18%/13%），柱高按 32 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_材料涨幅")


def fig3():
    fig, ax = page(
        "三方博弈",
        "谁扛成本，谁控产能",
        source="来源：公开报道与行业资料整理。",
        punch="价格不是谈出来的，是产能压出来的。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("面板厂", NAVY, "控产托价",
         "三季度\n京东方单季\n\n亏 9.96 亿。\n\n稼动率压到\n80% 上下，\n\n高世代线\n岁修停产。",
         "动作", "先减产，\n再涨价。"),
        ("整机厂", RED, "减采压库",
         "四季度\n采购量季减\n\n7%—8%。\n\n年底压库存，\n\n不接涨价。\n\n大尺寸只能\n慢慢接受。",
         "态度", "不接也得\n接一点。"),
        ("上游材料", TEAL, "量少价涨",
         "玻璃基板\n涨 10%—15%。\n\nPCB 涨\n15%—20%。\n\n驱动板涨\n25%—30%。",
         "逻辑", "高端被抢，\n普通也紧。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三方博弈")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
