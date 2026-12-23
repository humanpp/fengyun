# -*- coding: utf-8 -*-
"""《硬碳从 6 万降到 3 万五，钠电池的成本线全在这一步》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "为什么非硬碳不可",
        "钠离子插不进石墨层间",
        source="来源：行业技术资料、SMM、SPIR 2026。",
        punch="硬碳占钠电负极 90% 以上。",
        foot="说明：硬碳由生物质、树脂、沥青在 1000—1600℃ 烧结而成。")

    kpi_row(ax, [
        ("硬碳占比", "超 90%", "钠电负极主流", NAVY),
        ("成本降幅", "6—7 万 → 3.5—4 万", "2024 → 2026", RED),
        ("远期目标", "2.5 万以下", "现金成本 2.8 万", SLATE),
        ("产能利用率", "25.9%", "有效 6.3 万吨", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "硬碳的三个优点", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("层间距大", "钠离子进得去，锂电的石墨层间塞不下钠。"),
        ("孔隙多", "能容纳更多钠离子，容量更高。"),
        ("结构稳", "乱层结构不容易塌，循环性能好。"),
        ("代价", "首效低、批次一致性差、产碳率低。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.175, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_为什么是硬碳")


def fig2():
    fig, ax = page(
        "成本曲线",
        "两年降了四成多",
        source="来源：行业测算 2026；经济日报、新浪财经。",
        punch="前驱体从椰壳换成竹基，是降本的关键一步。",
        foot="说明：价格为市场均价区间，不同前驱体路线差异较大。")

    vbars(ax, [
        ("2024 年\n（万元/吨）", 6.5, GRAY),
        ("2026 年\n（万元/吨）", 3.75, NAVY),
        ("远期目标\n（万元/吨）", 2.5, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=8.0, label_size=8.2, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "椰壳占比降 21 个百分点，竹基升 11 个百分点", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "8 月果壳炭进口 2.69 万吨、增 125%，均价 818.5 美元/吨。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_成本曲线")


def fig3():
    fig, ax = page(
        "产能与利用率",
        "建了很多，能出货的很少",
        source="来源：行业研究报告 2026；GGII。",
        punch="产能的瓶颈不在设备，在良率与一致性。",
        foot="说明：名义产能与有效产能口径不同，不可直接相除理解。")

    columns(ax, [
        ("名义", GRAY, "35 万吨",
         "2024 年\n不足 10 万吨。\n\n2026 年\n跃升至 35 万吨。\n\n规划产能\n28.7 万吨/年。",
         "对照", "看着很热闹。"),
        ("有效", RED, "6.3 万吨",
         "稳定量产\n有效产能。\n\n产能利用率\n仅 25.9%。\n\n首效、一致性、\n良率都难。",
         "含义", "约七成产能\n是纸上的。"),
        ("价格", TEAL, "高端 5—6 万",
         "储能容量型\n2.5—3 万。\n\n高倍率型\n3—4 万。\n\n高端可达\n5—6 万元/吨。",
         "结构", "均价在跌，\n高端不减。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_产能与利用率")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
