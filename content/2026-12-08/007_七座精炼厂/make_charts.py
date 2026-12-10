# -*- coding: utf-8 -*-
"""《全球七座稀土精炼厂在中国以外，磁材厂开工九成》配套图表

事实口径：
  · 中国以外仅 7 座稀土氧化物精炼厂；头部磁材厂开工率约 90%。
  · 2027 年氧化镨钕缺口 6900 吨；氧化镨钕 72.75 万元/吨。
  · 电动车氧化镨钕用量 2025 年 2.48 万吨 → 2030 年 4.48 万吨。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, vbars)


def fig1():
    fig, ax = page(
        "一边七座厂，一边开工九成",
        "稀土供给与需求的四个关键数",
        source="来源：高盛研报 2026-12；中国证券报 2026-12-03；花旗研报。",
        punch="门槛不在挖矿，在把十七种元素分开。",
        foot="说明：精炼厂数量为高盛口径，可能不含试验线与小规模装置。")

    kpi_row(ax, [
        ("中国以外精炼厂", "7 座", "稀土氧化物口径", RED),
        ("头部磁材开工率", "90%", "约值", NAVY),
        ("2027 年缺口", "6900 吨", "氧化镨钕", TEAL),
        ("氧化镨钕", "72.75 万", "元/吨", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "从矿到磁体，要走四步", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("采矿", "得到稀土精矿。这一步全球都有，不算稀缺。"),
        ("冶炼分离", "把混合稀土拆成单一元素。最难、最值钱，卡在这里。"),
        ("金属化", "氧化物变成金属或合金，配套分离厂就近做。"),
        ("制磁", "做成钕铁硼永磁体，直接对接电机厂。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.176, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图1_七座厂")


def fig2():
    fig, ax = page(
        "增量主要来自车",
        "全球电动车氧化镨钕用量（万吨）",
        source="来源：高盛研报，经中国证券报 2026-12-03 引述。",
        punch="五年增两万吨，约占同期总增量的三分之二。",
        foot="说明：为机构测算值，随电动车产量与单车用量变化。")

    hbars(ax, [
        ("2030 年", 4.48, RED),
        ("2025 年", 2.48, NAVY),
    ], x_right=0.800, y_top=0.700, step=0.110, bar_h=0.070,
        value_fmt="{:.2f}", label_size=9.2, value_size=11.5, scale=4.48)

    card(ax, 0.045, 0.300, 0.900, 0.210, LIGHT, face=PALE)
    ax.text(0.068, 0.482, "三股力量在拉", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.464, 0.464], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("电动车", "基本盘。一台车用磁材 2 公斤以上，还要加镝和铽。"),
        ("机器人", "增量。几十个伺服电机，金力永磁该业务收入翻倍。"),
        ("风电", "稳定器。一台 5 兆瓦直驱风机用磁材五六吨。"),
    ]
    y = 0.432
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.146, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图2_需求增量")


def fig3():
    fig, ax = page(
        "钱在哪一环",
        "四步产业链的难与值",
        source="来源：行业公开资料汇总，2026-12。",
        punch="矿在全世界都有，能把十七种元素分开的厂只有那么几家。",
        foot="说明：萃取级数为行业通行量级，不同矿源与纯度要求差异较大。")

    columns(ax, [
        ("第一步", GRAY, "采矿",
         "· 稀土精矿\n"
         "· 全球多处有矿\n"
         "· 巴西越南俄罗斯\n"
         "· 澳大利亚也有\n"
         "· 门槛在环评",
         "特点", "资源不缺\n缺的是\n开采指标"),
        ("第二步", RED, "冶炼分离",
         "· 十七种元素\n"
         "· 化学性质极相似\n"
         "· 溶剂萃取几百级\n"
         "· 分离系数约 1.5\n"
         "· 三废处理重",
         "特点", "最难最值钱\n卡的就是\n这一环"),
        ("第三步", NAVY, "金属化",
         "· 氧化物变金属\n"
         "· 做成合金锭\n"
         "· 就近配套分离\n"
         "· 加工费透明\n"
         "· 16—17 万元/吨",
         "特点", "赚加工费\n不赚稀土\n涨价的差价"),
        ("第四步", TEAL, "制磁",
         "· 钕铁硼永磁\n"
         "· 车用要加镝铽\n"
         "· 成本加成定价\n"
         "· 传导有三到六月时滞\n"
         "· 高端才有溢价",
         "特点", "短期扛成本\n中期才受益\n看产品结构"),
    ], y=0.300, h=0.400, x0=0.045, gap=0.025, w=0.209)

    save(fig, "图3_价值链")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
