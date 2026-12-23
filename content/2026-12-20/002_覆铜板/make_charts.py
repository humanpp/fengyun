# -*- coding: utf-8 -*-
"""《覆铜板一年调了7次价，做电路板的厂不敢跟着涨》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "覆铜板这一年的涨价账",
        source="来源：建滔调价函（2026 年 3 月起）、上海证券报（2026-12-12）、德意志银行（2026-12）。",
        punch="板子的底板，一年被提了七次价。",
        foot="说明：涨幅为厂商调价函口径，不同规格差异较大。")

    kpi_row(ax, [
        ("年内调价", "7次", "普通覆铜板单轮 10%—15%", RED),
        ("高端板材", "+30%—40%", "AI 服务器用高频高速板", NAVY),
        ("电解铜现货", "9.6万元", "12 月中旬，每吨", TEAL),
        ("电路板供应", "仍紧张", "德银称情况还在恶化", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "一张涨价函背后，是三张原料报价单", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("铜箔", "铜价 9.6 万元/吨高位，铜箔按铜价加成加工费"),
        ("玻纤布", "电子级玻纤布部分规格年内涨超两倍"),
        ("树脂", "高频板用特种树脂依赖进口，供应集中"),
        ("下游", "普通板厂不敢同步涨价，只能自己吞"),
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
        "三样原料",
        "谁在把板价往上顶",
        source="来源：建滔调价函、上海钢联、长江有色金属网（2026-12）。",
        punch="高端板涨三成五，普通板一轮涨一成二。",
        foot="说明：电子布为部分规格年内涨幅，高端板为年内涨幅，普通板为单轮涨幅，单位 %。")

    vbars(ax, [
        ("电子布\n（年内 %）", 250, RED),
        ("高端覆铜板\n（年内 %）", 35, NAVY),
        ("普通覆铜板\n（单轮 %）", 12.5, SLATE),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.140, gap=0.105,
        scale=250.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "普通覆铜板一年调了 7 次，单轮涨 10%—15%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "高端板一年涨 30%—40%，用的是同一批铜箔与玻纤布。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三种涨幅")


def fig3():
    fig, ax = page(
        "三层账",
        "一块板子的钱怎么分",
        source="来源：公开报道与行业资料整理。",
        punch="上游涨价能传，下游压价先扛。",
        foot="说明：为产业链结构描述，不指向具体企业。")

    columns(ax, [
        ("上游原料", NAVY, "三样一起涨",
         "铜箔跟铜\n\n价走，玻纤\n\n布部分规格\n\n涨超两倍，\n\n特种树脂依\n\n赖进口。\n",
         "价格", "原料紧了\n不只一样。"),
        ("覆铜板厂", RED, "七轮调价函",
         "普通板单轮\n\n涨一成多。\n\n高端板年内\n\n涨三到四成。\n\n产线优先排\n\n高端订单。\n",
         "定价权", "高端满产\n普通缺料。"),
        ("电路板厂", TEAL, "两头受挤",
         "板料占成本\n\n三四成。\n\n高端线能跟\n\n着提价，普\n\n通线怕丢单\n\n只能硬扛。\n",
         "利润", "高端提价\n普通吞掉。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
