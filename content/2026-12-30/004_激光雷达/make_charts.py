# -*- coding: utf-8 -*-
"""《激光雷达从8.2万降到1297元，装进了8万块的车》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "激光雷达 2026：价降、量升",
        source="来源：行业研究、钛媒体、同花顺（2026-12）。",
        punch="8.2 万元 → 1297 元，量翻倍、钱难赚。",
        foot="说明：均价含 L4 产品；装车为前装标配口径。")

    kpi_row(ax, [
        ("禾赛综合均价（2020→2026Q2）", "8.2万→1297元", "五年降幅约 95%", RED),
        ("主流 128 线批量价", "跌破 1000 元", "2022 年为 8000—10000 元", NAVY),
        ("2025 年前装装车量", "338.6 万台", "同比 +120.1%", TEAL),
        ("2025 年渗透率", "约 11.15%", "2026 年 9 月单月 22.3%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "降价的四层原因", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("芯片", "发射、接收、处理做进专用芯片，零件减约 66%"),
        ("工序", "生产工序时间缩短 95% 以上，自动化率到 100%"),
        ("规模", "一年装车 300 多万颗，固定成本被摊薄"),
        ("竞争", "四家国产占前装 99.9%，只能靠价格抢订单"),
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
        "单价三年",
        "速腾聚创 ADAS 激光雷达平均售价（元）",
        source="来源：钛媒体（2026-12-24）引用速腾聚创年报数据。",
        punch="3000 → 2300 → 1816，三年降四成。",
        foot="说明：为 ADAS 激光雷达平均售价口径，不含机器人产品。")

    vbars(ax, [
        ("2023 年", 3000, SLATE),
        ("2024 年", 2300, NAVY),
        ("2025 年", 1816, RED),
    ], x0=0.060, base_y=0.385, max_h=0.275, width=0.200, gap=0.140,
        scale=3500.0, label_size=7.8, value_size=10.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "量增一倍，毛利率从 25.2% 掉到 14.6%",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "速腾 2026 前三季度 ADAS 销量 86.69 万台、+133.9%，毛利额却 -17.8%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_ADAS单价")


def fig3():
    fig, ax = page(
        "三层账",
        "激光雷达这条链：芯片、雷达厂、车企",
        source="来源：公开报道（2026-12）。",
        punch="雷达降价，车企省钱，中间的先扛。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("上游", NAVY, "被存储涨价顶",
         "激光芯片、\n接收器件；\n自研专用芯片\n成降本核心；\n车规内存\n23.2→89.4\n元/GB；\n闪存 0.5→\n1.7 元/GB。",
         "卡点", "存储来搅局"),
        ("雷达厂", RED, "量增利不增",
         "禾赛均价\n1297 元、\n毛利率约 41%；\n速腾毛利率\n14.6%、\n计提 1.37 亿；\n靠规模与\n自研省成本；\n机器人占\n比近四成。",
         "卡点", "两头受挤"),
        ("车企", TEAL, "只要便宜",
         "城区 NOA\n下探到\n8 万—13 万元\n车型；\n10—15 万元\n区间 1—10 月\n卖 313.7 万辆；\n硬件成本\n降到 3000—\n5000 元。",
         "结果", "降本压价"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
