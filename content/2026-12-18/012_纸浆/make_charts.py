# -*- coding: utf-8 -*-
"""《纸浆跌了 17%，港口压着 205 万吨，纸厂还在压价》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "外强内弱，跌价不增利",
        "2026 年 12 月纸浆的四个数",
        source="来源：隆众资讯（2026-12-18）、生意社（2026-12）。",
        punch="原料跌价，不等于下游赚钱。",
        foot="说明：期货与现货为不同口径，针叶与阔叶为不同品种。")

    kpi_row(ax, [
        ("纸浆期货", "4,592 元/吨", "较年初 −17.0%", RED),
        ("针叶浆", "4,800 元/吨", "较年初 −14.3%", NAVY),
        ("阔叶浆", "4,650 元/吨", "较年初 −1.1%", TEAL),
        ("港口库存", "205.4 万吨", "周环比去库 0.4 万吨", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么压不下去", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("库存", "12 月 3 日样本港口 217.1 万吨，环比 +2.1%"),
        ("进口", "11 月进口 312.3 万吨，环比 +11.4%"),
        ("供给", "印尼林业许可与浆厂火情，阔叶外盘有提涨意愿"),
        ("需求", "文化纸开工偏低，白卡与包装纸涨价函落地困难"),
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
        "三种价格",
        "同一个月，针叶跌、阔叶涨",
        source="来源：隆众资讯（2026-12-18）、生意社（2026-12）。",
        punch="阔叶有成本支撑，针叶被需求压着。",
        foot="说明：单位为元/吨，分别为针叶浆、阔叶浆与纸浆期货主力。")

    vbars(ax, [
        ("针叶浆\n（元/吨）", 4800, NAVY),
        ("阔叶浆\n（元/吨）", 4650, TEAL),
        ("期货主力\n（元/吨）", 4592, RED),
    ], x0=0.115, base_y=0.385, max_h=0.275, width=0.135, gap=0.110,
        scale=5400.0, label_size=7.8, value_size=10.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "阔叶较年初仅跌 1.1%，针叶跌 14.3%，期货跌 17.0%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位元/吨，分别为 12 月中旬现货与 12 月 18 日期货收盘。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_价格分化")


def fig3():
    fig, ax = page(
        "三种角色",
        "谁离资源近，谁离利润近",
        source="来源：公开资料整理。",
        punch="利润不在纸上，在浆上；浆的背后是树。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("有浆纸企", NAVY, "两头都有缓冲",
         "浆是自己的，\n\n成本可控。\n\n浆涨赚浆的钱，\n\n浆跌用低成本的\n浆造纸。\n\n林浆纸一体化，\n\n是保命不是多元。",
         "底气", "资源在自己\n手里。"),
        ("买浆纸企", RED, "永远被动",
         "浆全靠外购。\n\n浆涨成本被压，\n\n浆跌库存减值。\n\n成品纸价格战，\n\n成本降了也要\n\n让给客户。\n\n还得扛停机折旧。",
         "处境", "涨价扛成本，\n跌价扛库存。"),
        ("上游林与外盘", TEAL, "撑住成本",
         "阔叶受印尼\n\n供应扰动，\n外盘报价提涨；\n\n针叶海外检修，\n\n进口利润倒挂，\n\n贸易商不愿甩货。\n\n外盘撑多久，\n决定跌幅。",
         "变量", "外盘一松，\n还得再跌。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三种角色")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
