# -*- coding: utf-8 -*-
"""《冷媒只能装 150 克，性能最优点在 270 克》配套图表

事实口径：
  · 欧盟 ECE R121 对乘用车 R290 充注量上限 150g。
  · 台架研究最优公共充注量约 270g（回热循环 260—290g，补气 270—300g）。
  · R290 GWP 为 3，R134a 为 1430。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, vbars, columns)


def fig1():
    fig, ax = page(
        "120 克的缺口",
        "R290 车用系统的四个数",
        source="来源：欧盟 ECE R121 法规；中科院理化所与浙江三花联合台架研究。",
        punch="性能最优点，在红线之上 120 克。",
        foot="说明：最优充注量为台架研究值，不同系统设计差异很大。")

    kpi_row(ax, [
        ("充注量上限", "150 克", "ECE R121 对乘用车", RED),
        ("性能最优充注量", "约 270 克", "全工况台架研究", NAVY),
        ("缺口", "约 120 克", "只能靠集成去补", SLATE),
        ("GWP", "3 对 1430", "R290 对 R134a", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么必须换，又为什么难换", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("必须换", "配额按吨二氧化碳当量收费后，高 GWP 工质是一笔每年都要付的账。"),
        ("难换", "R290 是 A3 级强可燃，爆炸下限约 2.1%，安全只能靠物理隔离。"),
        ("所以", "冷媒被赶出座舱，座舱侧改走水，系统从一套变成两套。"),
        ("一句话", "整条设计链，都是从这条红线开始的。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_120克的缺口")


def fig2():
    fig, ax = page(
        "红线与最优",
        "R290 系统的充注量（克）",
        source="来源：欧盟 ECE R121；中科院理化所与浙江三花联合台架研究。",
        punch="性能希望多装，安全要求少装，差 120 克。",
        foot="说明：最优值为台架研究结论，量产目标值通常更低。")

    vbars(ax, [
        ("法规上限", 150, RED),
        ("台架最优", 270, NAVY),
    ], x0=0.160, base_y=0.385, max_h=0.275, width=0.140, gap=0.120,
        scale=270.0, label_size=9.0, value_size=13.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "怎么补这 120 克", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "只能靠把系统做小：换热器做小、管路做短、阀件集成。容积小了，同样性能需要的充注量就少——集成模块不是偏好，是被挤出来的。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_红线与最优")


def fig3():
    fig, ax = page(
        "三件事",
        "从一条红线推出整车架构",
        source="来源：塔塔汽车、智己汽车、采埃孚、法雷奥公开资料，经行业技术解读 2026。",
        punch="不是有人想出更好的方案，是被约束逼到唯一的解法。",
        foot="说明：各企业方案细节不同，此处为行业典型做法。")

    columns(ax, [
        ("第一件", RED, "换热器做小",
         "冷媒只在紧凑模块里\n装在发动机舱侧\n座舱改走水\n充注量从 500—600 克\n压到 120—150 克",
         "安全口径变了", "从整车级\n收敛到模块级"),
        ("第二件", NAVY, "管路做短",
         "接头数量要减到最少\n每个接头都是\n潜在泄漏点\n对 A3 工质\n这是安全指标",
         "接头即风险", "所以走向\n阀岛集成"),
        ("第三件", TEAL, "阀件集成",
         "五通阀替代 3 个电磁阀\n加 1 个单向阀\n切换约 5 秒\n体积控制在 32 升\n支持 27 种模式",
         "零件少、接头少", "减的是成本\n更是泄漏点"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三件事")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
