# -*- coding: utf-8 -*-
"""《氧化镨钕73.5万一吨：磁材厂只敢按需买，高价接不动》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "稀土：价格高位，成交清淡",
        source="来源：上海有色网（2026-12-21）、上海金属网（2026-12-22）、国信证券。",
        punch="从 40 多万的台阶，换到 70 多万。",
        foot="说明：价格为含税报价与机构均价，缺口为券商测算。")

    kpi_row(ax, [
        ("氧化镨钕", "73.5万元", "12-22 每吨，+5,000", RED),
        ("镨钕金属", "89.5万元", "每吨，+5,000", NAVY),
        ("前三季均价", "74.05万元", "同比 +57.46%", TEAL),
        ("2027 缺口", "0.48万吨", "占需求 3.7%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么涨着涨着没人接", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("价格", "氧化镨钕 73.5 万元、镨钕金属 89.5 万元一吨"),
        ("成交", "金属厂压价询单，磁材厂按需买、高价接不动"),
        ("订单", "年末结账、工业电机与家电淡季，补库意愿弱"),
        ("长期", "2027 年缺口 0.48 万吨，供给 +5%、需求 +6.1%"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.120, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "三年均价",
        "氧化镨钕前三季度均价",
        source="来源：上海有色网（2026-12-21）。",
        punch="同比涨五成七，价格换了一个台阶。",
        foot="说明：单位万元/吨，前三季度日均价，含税口径。")

    vbars(ax, [
        ("2025 前三季\n（万元/吨）", 47.03, SLATE),
        ("2026 前三季\n（万元/吨）", 74.05, RED),
        ("2026-12-22\n（万元/吨）", 73.5, NAVY),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.140, gap=0.105,
        scale=85.0, label_size=7.8, value_size=10.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "2025 年前三季均价 47.03 万元，2026 年前三季 74.05 万元，同比 +57.46%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "2026 年 9 月底 73.95 万元，相比 2025 年末 60.65 万元涨 21.93%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三年均价")


def fig3():
    fig, ax = page(
        "三层账",
        "稀土这条链谁最难受",
        source="来源：公开报道与机构数据整理。",
        punch="利润在上游和龙头，中间只赚加工费。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("矿与分离", NAVY, "有指标",
         "2027 年缺口\n0.48 万吨，占\n需求 3.7%。中\n国占全球矿产\n量 69.2%；再\n生料贡献逾\n四成供给。\n有指标最稳。",
         "吃肉", "供给受总量\n调控。"),
        ("金属厂", RED, "赚加工费",
         "氧化物做成金\n属，成本抬升、\n让价空间收窄。\n报价试探，等\n磁材厂接受；\n年末资金压\n力大。",
         "夹心", "原料涨，加\n工费薄。"),
        ("磁材与电机", TEAL, "接不动",
         "镨钕金属\n89.5 万元一\n吨。磁材厂低\n库存、按需采\n购；电机厂再\n被车厂、家电\n厂压价，利润\n最容易被夹。",
         "最难受", "原料涨、产\n品难涨。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
