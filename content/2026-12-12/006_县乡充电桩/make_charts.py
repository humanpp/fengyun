# -*- coding: utf-8 -*-
"""《充电站一度电只赚 4 分钱，县城一天要 25 单才打平》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "四个关键数",
        "这门生意的核心不在电价，在单量",
        source="来源：央视《经济半小时》报道，转引自三个皮匠报告 2026。",
        punch="设备和租金按满负荷付，收入按实际来客收。",
        foot="说明：单桩年净利为行业均值，含大量低效存量站。")

    kpi_row(ax, [
        ("一度电净利", "4 分", "头部运营商账本", RED),
        ("全行业利用率", "5.1—6.1%", "盈亏线在 8.5%", NAVY),
        ("单桩年净利", "−1820 元", "行业平均", SLATE),
        ("亏损或微利场站", "超六成", "TOP5 也仅 32% 打平", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "两极分化比平均数更刺眼", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("好站", "单桩月均充电量可达 6804 度，回本 1—2 年。"),
        ("一般", "约 2310 度。"),
        ("差站", "老旧交流桩月均只有 100 多度，几十倍差距。"),
        ("结构", "直流桩日均 83 度，交流桩 9.6 度，差 8.6 倍。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个关键数")


def fig2():
    fig, ax = page(
        "六个桩的账",
        "一个县城站，一天要 25 单才打平",
        source="来源：今日头条《县域充电站，一天多少单才打平》2026。",
        punch="527 除以 21，等于 25。平均一根桩一天 4 单多。",
        foot="说明：个案取值，不同县城租金与车流差异很大。")

    hbars(ax, [
        ("月成本（元）", 15800, RED),
        ("日成本（元）", 527, NAVY),
        ("日单量打平（单）", 25, TEAL),
        ("单均毛利（元）", 21, SLATE),
    ], x_right=0.760, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{}", label_size=8.6, value_size=9.4, scale=15800.0)

    card(ax, 0.045, 0.205, 0.900, 0.215, LIGHT, face=PALE)
    ax.text(0.068, 0.398, "这些钱花在哪", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.380, 0.380], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("投资", "六个 120 千瓦桩，设备加变压器加土建 70—90 万元。"),
        ("折旧", "按 8 年算，月约 8300 元。"),
        ("每月", "租金 4000 + 人工 3000 + 维护 500，合计约 15,800 元。"),
        ("收入", "一单 35 度电，服务费差价 6 毛，毛利 21 元。"),
    ]
    y = 0.350
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_县域站的账")


def fig3():
    fig, ax = page(
        "好站与差站",
        "同一个行业，两种命运",
        source="来源：三个皮匠报告 2026 引运营商公开数据。",
        punch="不是行业不行，是位置不行。涨价救不了位置。",
        foot="说明：日均单桩充电量为优质站点口径。")

    kpi_row(ax, [
        ("优质站点", "300 度+", "日均单桩充电量", TEAL),
        ("回本周期", "1—2 年", "优质站点", TEAL),
        ("大量场站", "不足 100 度", "日均充电量", RED),
        ("运营毛利率", "40%+", "靠关停低效站与平台收入", NAVY),
    ], x0=0.050, y=0.640, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.290, LIGHT, face="white")
    ax.text(0.068, 0.562, "同一个行业里的三种站", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.544, 0.544], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("国道站", "六成收入来自过路新能源货车，日 8—10 单，单次 60 度。"),
        ("小区门口", "晚上满、白天空，白天利用率不到一成。"),
        ("城区站", "网约车对价格最敏感，服务费高五毛就跑到隔壁。"),
        ("结论", "跟着车队、物流园、驾校建，不跟着「有车」建。"),
    ]
    y = 0.512
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.046

    save(fig, "图3_好站与差站")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
