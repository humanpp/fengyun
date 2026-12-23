# -*- coding: utf-8 -*-
"""《每五辆出口摩托就有一辆来自江门，但电动化慢了半拍》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "全国五分之一产量，四分之一出口",
        "江门摩托的四个数",
        source="来源：澎湃新闻、南方日报、中新社（2026）。",
        punch="半小时配齐一台车，才叫产业带。",
        foot="说明：产量与出口为地方统计口径，含整车及集群口径差异。")

    kpi_row(ax, [
        ("2025 出口额", "192.7 亿元", "占全国近 1/4", NAVY),
        ("2025 产量", "543.38 万辆", "占全国约 1/5", TEAL),
        ("2026 前三季", "161 亿元", "同比 +13.1%", RED),
        ("自主品牌", "高近 20 个百分点", "对比全国平均", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "半小时配齐一台车，靠什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("配套", "发动机、车架、覆盖件、传动、电器，半小时车程内齐"),
        ("主体", "规上企业超 110 家，整车规上企业 24 家"),
        ("规模", "年产 5 万辆以上的企业有 16 家"),
        ("市场", "出口 80 多个国家和地区，2026 年出口 386.5 万辆"),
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
        "出口金额",
        "三个统计区间，一条向上的线",
        source="来源：中新社（2026）、澎湃新闻（2026-11）。",
        punch="量在涨，但电动化这块钱还没花出去。",
        foot="说明：三个数统计区间不同，分别为全年、前三季度、区级 1—10 月。")

    vbars(ax, [
        ("2025 全年\n（亿元）", 192.7, NAVY),
        ("2026 前三季\n（亿元）", 161.0, TEAL),
        ("蓬江区 1—10 月\n（亿元）", 100.0, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.135, gap=0.100,
        scale=200.0, label_size=7.8, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "2026 年前三季度出口额 161 亿元，同比增长 13.1%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位亿元，统计区间不同仅作量级对照，柱高按 200 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三条曲线")


def fig3():
    fig, ax = page(
        "燃油、电动、出海",
        "三条腿，各有各的账",
        source="来源：行业访谈与公开报道整理。",
        punch="江门赚的是燃油的钱，要花的是电动的钱。",
        foot="说明：为结构性描述，不代表具体企业规划。")

    columns(ax, [
        ("燃油", NAVY, "还能撑 5 到 10 年",
         "行业判断仍是\n基本盘。\n\n中大排量玩乐\n\n还在高增长。\n\n通路车成本\n压到极致，\n\n维修网点遍地。",
         "优势", "渠道几十年，\n供应链齐全。"),
        ("电动", RED, "增量赛道",
         "300cc 以下\n\n通勤电动化加快。\n\n电池、电机、\n电控全是新配套。\n\n核心成本在\n电池别人手里。",
         "难点", "做的不是\n同一门生意。"),
        ("出海", TEAL, "自主品牌高",
         "自有品牌出口\n比全国平均\n\n高近 20 个百分点。\n\n大长江 2026 年\n\n预计突破 320 万辆，\n出口 80 多国。",
         "门槛", "品牌越强，\n售后越重。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三条路")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
