# -*- coding: utf-8 -*-
"""
《用微生物造东西，成了一个万亿产业》配套图表

事实口径（《生物制造产业发展十五五规划》，工信部等四部门，2026-12）：
  · 现有产值规模突破 1.1 万亿元；2030 年力争较十四五末翻一番。
  · 研发投入强度达 5%；非粮原料占比超 15%；10 个 500 亿级、20 个百亿级集聚区。
  · 短板：高性能菌株与酶制剂、部分装备、中试平台、原料多元化。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "1.1 万亿，到翻一番",
        "生物制造的规模与目标",
        source="来源：《生物制造产业发展十五五规划》（2026-12）。翻一番为预期性目标。",
        punch="用微生物造东西，已经是一门万亿级的生意。",
        foot="事实来源：产值规模突破 1.1 万亿元；2030 年力争较十四五末翻一番。")

    kpi_row(ax, [
        ("现有规模", "1.1 万亿", "产值规模", NAVY),
        ("2030 目标", "翻一番", "较十四五末", RED),
        ("研发强度", "5%", "重点生产企业", TEAL),
    ], x0=0.045, y=0.575, w_each=0.283, h=0.145, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.190, LIGHT, face="white")
    ax.text(0.068, 0.462, "你身边已经有这些东西", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.442, 0.442], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("味精", "发酵生产，最经典的生物制造产品。"),
        ("玻尿酸", "面膜与护肤品里的，靠微生物发酵。"),
        ("聚乳酸", "可降解餐具与塑料的原料。"),
    ]
    y = 0.405
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图1_万亿到翻番")


def fig2():
    fig, ax = page(
        "四个短板，都在关键位置",
        "规模不小，但核心部件还要靠人",
        source="来源：《生物制造产业发展十五五规划》。",
        punch="菌株好不好，直接决定产率、成本和能不能产业化。",
        foot="说明：本图为规划所列问题的归纳，不针对任何具体企业。")

    rows = [
        ("菌株与酶制剂", "高性能工业菌株是核心，部分仍依赖进口或国外专利。", RED),
        ("装备", "发酵罐、分离纯化设备、在线监测仪器，高端产品有差距。", NAVY),
        ("中试平台", "实验室到量产之间的一步，投入大、风险高，很多企业跨不过去。", TEAL),
        ("原料多元化", "目前主要用玉米等粮食，非粮原料利用还不成熟。", SLATE),
    ]
    y = 0.700
    for name, note, color in rows:
        card(ax, 0.045, y - 0.090, 0.900, 0.100, color, lw=1.1)
        ax.text(0.070, y - 0.040, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.220, y - 0.040, note, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.112

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "规划六方面任务里，有一项是「深化人工智能融合」——用预测替代试错，缩短研发周期。",
            fontsize=7.4, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三个短板")


def fig3():
    fig, ax = page(
        "为什么这条路值得走",
        "不只是环保，是原料与工艺的换轨",
        source="来源：基于规划与公开信息的产业分析。",
        punch="生物制造不是替代化工，是在化工做不到的地方开新路。",
        foot="说明：本图为优势的定性归纳，不含具体品类的成本对比。")

    columns(ax, [
        ("传统化工路线", GRAY, "依赖石油",
         "· 原料来自石油\n"
         "· 常需高温高压，能耗高\n"
         "· 有起火爆炸风险\n"
         "· 部分分子结构难以合成",
         "特点", "成熟、规模化，\n但受制于原料与能耗。"),
        ("生物制造路线", TEAL, "用微生物",
         "· 原料是淀粉、糖、秸秆\n"
         "· 常温常压，能耗低\n"
         "· 过程温和，安全性好\n"
         "· 酶催化可精准合成特定结构",
         "特点", "成本与产率仍在爬坡，\n但方向确定。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图3_为什么值得走")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
