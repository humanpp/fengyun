# -*- coding: utf-8 -*-
"""《1.6T 光模块涨到 2000 美元，卡在一块磷化铟衬底上》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "订单很满，现金很薄",
        "2026 年光模块的四个数",
        source="来源：OFweek、全景网、同花顺财经（2026 年 11—12 月）。",
        punch="订单能见度拉到了两年，利润却没变成现金。",
        foot="说明：出货与市场规模为机构预测口径，不同机构统计范围不同。")

    kpi_row(ax, [
        ("全球市场", "285 亿美元", "同比 +60%", NAVY),
        ("1.6T 出货", "3,283 万只", "2027 年 7,136 万只", TEAL),
        ("1.6T 售价", "2,000 美元", "一年涨 67%", RED),
        ("激光器缺口", "一度 60%", "高端国产化约 4%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "利润变成了什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("净利", "三家龙头前三季归母净利合计 357 亿元"),
        ("现金", "同期经营活动现金流净额只有 109 亿元"),
        ("存货", "某头部三季度末 238.78 亿元，较年初多 112 亿元"),
        ("应收", "某头部由 62.77 亿元增至 173.09 亿元"),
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
        "磷化铟衬底",
        "需求是有效产能的四倍",
        source="来源：OFweek 光通讯网（2026-12）。",
        punch="4 英寸衬底均价一年涨超 65%，仍然排不上队。",
        foot="说明：需求为 2026 年全球预测区间，有效产能指能稳定交货的部分。")

    vbars(ax, [
        ("需求低值\n（万片）", 260, NAVY),
        ("需求高值\n（万片）", 300, TEAL),
        ("有效产能\n（万片）", 67.5, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.110,
        scale=320.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "有效产能只够需求的四分之一，一条长晶线扩产以年计", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位均为万片：需求 2026 年预测区间 260—300 万片，有效产能 60—75 万片。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_衬底的缺口")


def fig3():
    fig, ax = page(
        "同一轮涨价，三类角色",
        "谁在锁料，谁在垫钱",
        source="来源：公开报道整理。",
        punch="真正定价的不是模块厂，是那片圆片和那颗激光器。",
        foot="说明：为行业角色的一般性描述，不指向具体企业。")

    columns(ax, [
        ("云厂商", NAVY, "提前两年锁产能",
         "英伟达 1.6T\n采购上调到\n2,000 万只。\n\n谷歌从 500 万\n加码到 1,000 万只。\n\n2028 年的\n需求指引也给了。",
         "代价", "提前下注，\n押错就压库。"),
        ("模块厂", RED, "利润压在存货里",
         "年降 15% 是常态，\n\n头部控在 8%—12%。\n\n为了保交付，\n\n先打钱、先压货。\n\n现金低于净利。",
         "风险", "客户一调指引，\n库存要重估。"),
        ("上游芯片", TEAL, "有货就有价",
         "200G 激光器\n缺口一度 60%。\n\n高端国产化\n约 4%。\n\n客户直接出资\n包产线。",
         "关键", "产能放不出来，\n就得排队。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三类角色")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
