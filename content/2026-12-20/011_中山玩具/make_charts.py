# -*- coding: utf-8 -*-
"""《一笔6740万港元的货款，压垮了中山一家35年的玩具厂》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "一笔货款与一家工厂的现金",
        source="来源：万维智能科技公告（2026-12）、公开报道（2026）。",
        punch="一个客户欠的钱，比公司手里所有现金还多。",
        foot="说明：货币单位为港元，应收折人民币约 5745 万元。")

    kpi_row(ax, [
        ("应收货款", "6740万", "港元，一名客户拖欠", RED),
        ("第一大客户", "71.5%", "占 2025 年营收", NAVY),
        ("前五大客户", "93%", "应收七成多在第一位", TEAL),
        ("账上现金", "<6000万", "2026 年 6 月底", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "一家 35 年代工厂的现金流", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("订单", "客户下单，工厂先垫原料、工资、水电"),
        ("交付", "货发出去，验收后按账期等回款"),
        ("回款", "一个客户延迟付款 6740 万港元"),
        ("断点", "供应商上门、工资排期，12 月 6 日停产"),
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
        "这笔款有多重",
        "应收、现金与半年营收对比",
        source="来源：万维智能科技公告（2026-12）。",
        punch="应收比现金多，一场延迟付款就停摆。",
        foot="说明：单位万港元，现金为 2026 年 6 月底不到 6000 万。")

    vbars(ax, [
        ("账上现金\n（万港元）", 6000, SLATE),
        ("被拖欠货款\n（万港元）", 6740, RED),
        ("半年营收\n（万港元）", 16000, NAVY),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.140, gap=0.105,
        scale=17000.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "应收 6740 万，占 2025 年全年营收的 17.6%，超过账上现金", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "集团已暂停为该客户生产，并暂停交付约 970 万港元的成品。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_一笔款多重")


def fig3():
    fig, ax = page(
        "三层账",
        "代工厂为什么被一笔款拖垮",
        source="来源：公告与公开报道整理。",
        punch="订单不等于利润，利润不等于现金。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("客户", NAVY, "太集中",
         "第一大客户占\n营收 71.5%，\n前五大约 93%。\n应收七成多在\n第一客户名下。\n一个客户慢，\n全厂跟着停。",
         "命脉", "付款节奏绑定\n一家客户。"),
        ("成本", RED, "刚性上涨",
         "最低工资社保\n逐年上调，塑\n料跟着油价涨，\n人民币升值约\n4%，汇兑亏一\n千多万港元。",
         "挤利润", "营收覆盖不\n了固定成本。"),
        ("现金", TEAL, "被抽干",
         "应收比现金多。\n今年 1 月供股\n净筹 1.767 亿，\n先拿去还债。\n供应商上门，\n12 月 6 日停产。",
         "断流", "垫资垫到\n发不出工资。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
