# -*- coding: utf-8 -*-
"""《管道售价每吨降 187 元，毛利率反而升到 30%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "量价齐降，毛利率反升",
        "2026 年上半年的四个数",
        source="来源：中国联塑 2026 年中期业绩（2026-08-28）。",
        punch="利润不在销售部，在采购部；不在价格里，在库存里。",
        foot="说明：为集团与管道业务口径，平均售价为吨口径。")

    kpi_row(ax, [
        ("管道收入", "102.84 亿元", "集团 119.12 亿元 −4.5%", NAVY),
        ("管道均价", "8,502 元/吨", "同比降 187 元", SLATE),
        ("管道毛利率", "30.0%", "上年同期 29.4%", RED),
        ("海外收入", "+36.2%", "占比 8.5%→12.1%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么降价还能提毛利", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("原料", "PVC（聚氯乙烯）、PE（聚乙烯）随煤与原油波动"),
        ("手法", "战略采购与储备，把成本锁在较低位置"),
        ("需求", "市政、地产、城市更新三条线一起慢"),
        ("出海", "东南亚、非洲、北美设厂，管道靠本地基地卖"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "毛利率的对比",
        "不是变强了，是少跌了",
        source="来源：中国联塑 2026 年中期业绩（2026-08-28）。",
        punch="毛利率永远在 25%—30% 打转，两头都没有定价权。",
        foot="说明：单位为 %，分别对应集团整体与核心管道业务口径。")

    vbars(ax, [
        ("整体毛利率\n前一年（%）", 28.2, SLATE),
        ("整体毛利率\n本期（%）", 28.8, NAVY),
        ("管道毛利率\n本期（%）", 30.0, RED),
    ], x0=0.115, base_y=0.385, max_h=0.275, width=0.135, gap=0.110,
        scale=35.0, label_size=7.8, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "净利率 5.8%：100 元收入，最后留下 5.8 元", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位为 %，口径为整体与管道业务，柱高按 35 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_毛利率")


def fig3():
    fig, ax = page(
        "三种角色",
        "谁被两头夹着",
        source="来源：公开资料整理。",
        punch="总量在缩，龙头在涨，这是同时成立的两件事。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("建材厂", NAVY, "靠采购和周转",
         "售价降 187 元，\n\n还能提毛利，\n\n靠库存买得便宜。\n\n净利率只有\n5.8%，\n\n靠规模与周转\n把利润做大。",
         "本质", "规模生意，\n不是毛利生意。"),
        ("工程端", RED, "账期才是门槛",
         "市政基建\n\n开工与回款偏慢。\n\n城市更新有\n政策红利，\n\n但传导周期长。\n\n管道是标准品，\n价差极小。",
         "门槛", "交期、账期，\n不是价格。"),
        ("上游原料", TEAL, "跟煤和油走",
         "PVC 看煤与电，\n\nPE 看原油。\n\n价格一反弹，\n\n终端提不动价，\n\n毛利率立刻回头。\n\n采购时点\n就是利润。",
         "变量", "原料反弹\n是第一风险。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三种角色")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
