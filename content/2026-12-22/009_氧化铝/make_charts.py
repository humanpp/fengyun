# -*- coding: utf-8 -*-
"""《氧化铝堆到793万吨：广西新产能还在放，铝价靠什么撑》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, flow)


def fig1():
    fig, ax = page(
        "四个数",
        "铝：上游松，下游淡",
        source="来源：上海有色网（2026-12-17）、上海中期期货（2026-12-22）。",
        punch="两头都在累库，中间没有需求。",
        foot="说明：库存、开工率为机构周度口径，价格为现货均价。")

    kpi_row(ax, [
        ("氧化铝库存", "793.1万吨", "周 +4.3 万吨", RED),
        ("氧化铝主力", "2,682元", "夜盘 +0.79%", NAVY),
        ("铝锭社会库存", "42.6万吨", "周 +0.9 万吨", TEAL),
        ("铝加工开工率", "61.3%", "龙头周度 -0.5pp", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么氧化铝过剩、铝价横盘", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("供给增", "广西氧化铝新产能持续释放，山西河南开工略降"),
        ("需求平", "电解铝运行产能稳定，氧化铝消费没有增量"),
        ("铝加工", "淡季订单不足、铝价观望，龙头开工率 61.3%"),
        ("铝价撑", "成本线、产能约束托底；海外宽松预期压制"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.148, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "这条链",
        "从铝土矿到铝加工",
        source="来源：上海钢联（2026-12-21）、上海中期期货（2026-12-22）。",
        punch="炼一吨铝，大约要 1.9 吨氧化铝。",
        foot="说明：为产业链示意，价格与开工率为近期公开数据。")

    flow(ax, [
        ("铝土矿", "矿价看品位", SLATE),
        ("氧化铝", "2,660 元", NAVY),
        ("电解铝", "19,830 元", RED),
        ("铝加工", "开工 61.3%", TEAL),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025)

    card(ax, 0.045, 0.290, 0.900, 0.270, LIGHT, face="white")
    ax.text(0.068, 0.532, "每个环节的处境", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.514, 0.514], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("矿端", "国产矿品位差异大，好矿值钱；进口矿受海外配额影响"),
        ("氧化铝", "产能过剩、库存 793 万吨，议价权在买方手里"),
        ("电解铝", "产能高位稳定，氧化铝跌价反而降成本"),
        ("铝加工", "建筑型材、铝棒跟着地产基建走，淡季开工六成出头"),
    ]
    y = 0.474
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.148, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.048

    save(fig, "图2_这条链")


def fig3():
    fig, ax = page(
        "三层账",
        "铝这条链谁最难受",
        source="来源：公开数据与机构调研整理。",
        punch="过剩的那一段最难受，邻居反而舒服。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("氧化铝厂", NAVY, "最难受",
         "广西新产能持\n续释放，库存\n793.1 万吨，\n一周又增 4.3\n万吨。价格\n2,660 元一\n吨，下游不缺\n货。",
         "过剩", "议价权在电\n解铝厂手里。"),
        ("电解铝厂", RED, "相对舒服",
         "运行产能稳定，\n供给刚性；氧\n化铝每跌 100\n元，一吨铝成\n本就少约 190\n元。铝价\n19,830 元。",
         "稳", "成本降、售\n价横，利润\n能维持。"),
        ("铝加工厂", TEAL, "看订单",
         "龙头开工率\n61.3%，环比\n-0.5 个点。铝\n棒 20,500 元，\n佛山加工费\n590—640 元。\n建筑型材跟\n地产走。",
         "淡季", "原料跌了，\n加工费别跟\n着跌。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
