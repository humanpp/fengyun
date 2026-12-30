# -*- coding: utf-8 -*-
"""《全国每出口5辆摩托，1辆来自江门：一辆只卖704美元》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "中国摩托车 2026 年 1—11 月出口",
        source="来源：中国摩托车商会（2026-12-23）、江门日报（2026-12-28）。",
        punch="1435.89 万辆，平均一辆 704 美元。",
        foot="说明：整车出口口径，不含零部件；均价为总额除以总量。")

    kpi_row(ax, [
        ("1—11 月出口量", "1435.89 万辆", "同比 +18.39%", RED),
        ("1—11 月出口额", "101.03 亿美元", "折合单辆约 704 美元", NAVY),
        ("江门 2025 年出口额", "210 亿元", "约占全国近四分之一", TEAL),
        ("蓬江 1—10 月出口", "99.7 亿元", "同比 +20.8%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "一辆车 704 美元里有什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("出厂", "通路车 125cc、150cc 为主，出厂价约 3000—4000 元"),
        ("路上", "海运费、保险费、认证费、关税，一层一层扣"),
        ("渠道", "国外经销商、终端门店再加价，利润留在当地"),
        ("结果", "量在涨、价在压，单车赚的是加工钱"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "出口榜",
        "2026 年 1—11 月摩托车出口前三（万辆）",
        source="来源：中国摩托车商会（2026-12-23）。",
        punch="大长江 208 万辆第一，大冶 121 万辆第三。",
        foot="说明：整车出口量口径；其余企业未列示。")

    vbars(ax, [
        ("大长江\n（江门）", 208.04, RED),
        ("隆鑫\n（重庆）", 129.41, NAVY),
        ("广东大冶\n（江门）", 120.67, TEAL),
    ], x0=0.060, base_y=0.385, max_h=0.275, width=0.190, gap=0.120,
        scale=240.0, label_size=7.4, value_size=10.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "出口前十中有 9 家来自广东、重庆；江门占 3 席",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "大长江是业内唯一出口超 200 万辆的企业，其余头部差距明显。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_出口榜")


def fig3():
    fig, ax = page(
        "三层账",
        "江门摩托这条链：整车、配套、海外",
        source="来源：南方日报（2026-12-28）、江门日报（2026-12-28）。",
        punch="配套在本地，利润在海外，压力在配套。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("整车", NAVY, "头部集中",
         "蓬江 17 家整车\n规上企业；\n大长江出口\n208 万辆、\n大冶 121 万辆；\n本地配套\n半小时圈；\n整车赚「量」，\n大排量赚\n「溢价」。",
         "卡点", "品牌与渠道"),
        ("配套", RED, "被年降",
         "超 300 家零部件\n企业；\n按件计价、\n按年降本；\n钢材、铝材、\n油漆、人工\n层层压；\n订单跟着\n整车走。",
         "卡点", "议价最弱"),
        ("海外", TEAL, "增量在海外",
         "1—11 月出口\n1435.89 万辆、\n+18.39%；\n均价 704 美元；\n国内增速\n只有 5% 左右；\n关税、汇率、\n本地化竞争\n三重风险。",
         "结果", "只靠出口"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
