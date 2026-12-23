# -*- coding: utf-8 -*-
"""《猪粮比4.2:1，自繁自养头均亏230元，已经连亏十个月》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "生猪：价跌、亏钱、饲料不紧",
        source="来源：正大猪博士（2026-12-21）、行业周度分析（2026-12-21）。",
        punch="卖一头亏一头，但猪还在往外走。",
        foot="说明：价格为全国均价，亏损为行业测算口径。")

    kpi_row(ax, [
        ("外三元生猪", "9.7元", "每公斤，同比 -16.2%", RED),
        ("猪粮比", "4.2:1", "盈亏线 6:1", NAVY),
        ("自繁自养", "-230元", "每头，连亏超 10 个月", TEAL),
        ("玉米均价", "2,179元", "每吨，同比 -4.2%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么亏着还在养", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("现金账", "亏的是含折旧的总账，饲料、兽药等现金开支还能撑"),
        ("大场顶", "规模场现金厚、融资多，亏损期反而补栏抢份额"),
        ("仔猪跌", "仔猪价同比跌近三成，外购育肥成本在降，又有人补栏"),
        ("需求弱", "猪肉均价同比 -11.8%，屠宰开工率只有 37%"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.130, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "头均亏多少",
        "两种模式的养殖亏损",
        source="来源：行业周度分析（2026-12-21）、发改委价格监测（2026-12-20）。",
        punch="外购仔猪育肥，比自繁自养还多亏一百元。",
        foot="说明：单位元/头，行业测算口径，按 125 公斤出栏估算。")

    vbars(ax, [
        ("自繁自养\n（元/头）", 230, NAVY),
        ("外购仔猪育肥\n（元/头）", 335, RED),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.160, gap=0.170,
        scale=400.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "自繁自养头均亏约 230 元，外购仔猪育肥头均亏 335 元", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "完全成本 11.4—12.2 元/公斤，猪价 9.62 元，单头亏损还没到逼着杀母猪的程度。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_头均亏多少")


def fig3():
    fig, ax = page(
        "三层账",
        "这条链谁在亏",
        source="来源：公开报道与机构数据整理。",
        punch="终端太弱，整条链一起磨底。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("养殖端", NAVY, "连亏十个月",
         "猪价 9.7 元\n一公斤，自\n繁自养头均\n亏 230 元，\n外购育肥头\n均亏 335 元。",
         "磨底", "亏现金之前\n不会大杀母\n猪。"),
        ("饲料端", RED, "玉米不缺",
         "港口玉米库存\n同比多两倍，\n进口玉米比\n国产便宜 125\n元一吨。豆\n粕油厂也亏。",
         "宽松", "替代品分流，\n饲料成本没\n起来。"),
        ("屠宰端", TEAL, "开工三成七",
         "收购价、白\n条价都在跌，\n利差只是略\n微修复。开\n工率 37%，\n不敢多收。",
         "偏冷", "猪多、肉多、\n买的人少。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
