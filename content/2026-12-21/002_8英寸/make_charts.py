# -*- coding: utf-8 -*-
"""《被台积电砍掉的8英寸产线，今年满载还涨价两成》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "8 英寸晶圆线：从被砍到满载",
        source="来源：集邦咨询（2026）、公开报道（2026-11、12）。",
        punch="一条要被淘汰的产线，被 AI 的电源需求接住了。",
        foot="说明：产能利用率与涨幅为机构预测口径，单位 % 或区间。")

    kpi_row(ax, [
        ("8英寸总产能", "-2.4%", "2026 年全球萎缩", RED),
        ("产能利用率", "90%", "2026 下半年十大代工", NAVY),
        ("代工涨幅", "5%—20%", "2026 年全线报价", TEAL),
        ("2027 再涨", "10%—20%", "台湾成熟制程厂", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "谁在砍，谁在抢", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("砍产能", "台积电 2025 年起减 8 英寸，目标 2027 部分厂区停产"),
        ("抢产能", "一台 AI 机柜约用 200 颗电源管理元件，多数在成熟制程"),
        ("涨价", "2025 下半年止跌，2026 年全线涨 5%—20%"),
        ("大陆承接", "中芯 8 英寸等效出货首破 300 万片，利用率 97.3%"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.164, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "产能利用率",
        "全球前十大代工厂的 8 英寸线",
        source="来源：集邦咨询（2026）。",
        punch="从八成到九成，只用了一年。",
        foot="说明：单位 %，2026 年下半年为预测值。")

    vbars(ax, [
        ("2025 年\n（%）", 80, SLATE),
        ("2026 全年\n（%）", 88, NAVY),
        ("2026 下半年\n（%）", 90, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.140, gap=0.105,
        scale=100.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "8 英寸总产能 2026 年萎缩 2.4%，利用率却升到九成", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "一边砍产能、一边被 AI 电源芯片填满，报价跟着涨了 5%—20%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_产能利用率")


def fig3():
    fig, ax = page(
        "三层账",
        "8 英寸这条链谁在赚",
        source="来源：公开报道与券商点评整理。",
        punch="满载时，卖的是排产资格。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("海外大厂", NAVY, "主动砍产能",
         "台积电 2025\n年起减 8 英\n寸，三星更积\n极。目标 2027\n年部分厂区全\n面停产，腾给\n12 英寸。",
         "撤出", "利润薄、客\n户小，不做了。"),
        ("AI 需求", RED, "填满老产线",
         "一台 AI 机柜\n约 200 颗电\n源管理元件，\n加上驱动、功\n率器件，都在\n成熟制程上。",
         "外溢", "先进制程挤\n出成熟订单。"),
        ("大陆代工", TEAL, "量价齐升",
         "中芯三季度\n出货首破 300\n万片，利用率\n97.3%，单价\n+1.8%。华虹\n利用率 102.9%。",
         "承接", "产能打满，\n调价落地。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
