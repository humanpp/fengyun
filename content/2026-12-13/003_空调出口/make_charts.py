# -*- coding: utf-8 -*-
"""《空调出口涨了 3.8%，一台均价还是 145 美元》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "四个关键数",
        "量在，价不在",
        source="来源：产业在线与海关总署，转引自三个皮匠报告 2026。",
        punch="多卖了几台，没多赚几个钱。",
        foot="说明：24.9% 与 3.8% 为 2026 年 10 月单月同比，145.41 美元为 2025 年均价。")

    kpi_row(ax, [
        ("内销出货", "-24.9%", "连续四个月双位数下滑", RED),
        ("出口量", "+3.8%", "7 月以来回暖", NAVY),
        ("出口均价", "145.41 美元", "比上一年还低 0.5 美元", SLATE),
        ("渠道库存", "5623 万台", "同比 +11%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "价格这条线，一路往下", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("1.5 匹挂机", "线上均价从 2536 元降到 2101 元，跌 17.2%。"),
        ("2026 年 6 月", "零售均价同比 -2%，全渠道均价环比跌超 6%。"),
        ("双十一", "空调零售量额双降，均价跌 5.2%。"),
        ("要命的地方", "降了价，量还没起来。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.200, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个关键数")


def fig2():
    fig, ax = page(
        "剪刀差",
        "上游涨、下游跌，中间剪掉",
        source="来源：经济日报 2026；广发证券与国金证券研报。",
        punch="利润降幅是收入降幅的两倍多。",
        foot="说明：为 2026 年三季度 A 股家电板块口径。")

    hbars(ax, [
        ("营收同比", 3.3, GRAY),
        ("归母净利同比", 8.5, RED),
        ("毛利率下滑（pct）", 1.4, NAVY),
    ], x_right=0.780, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="-{}%", label_size=8.6, value_size=9.4, scale=9.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "成本这头多重", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("铜占比", "占空调整机成本约 20%—30%。"),
        ("敏感度", "铜每涨 1 万元/吨，1.5 匹单台成本增 200—300 元。"),
        ("二季度", "铜、铝均价同比分别涨 40.0% 与 45.9%。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.168, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_剪刀差")


def fig3():
    fig, ax = page(
        "三层承压",
        "需求、成本、库存一起挤",
        source="来源：三个皮匠报告 2026；经济日报 2026。",
        punch="锁不住成本的那一端，涨跌都挨打。",
        foot="说明：套保额度为授权上限、可滚动使用。")

    columns(ax, [
        ("需求端", NAVY, "-11.7%",
         "2026 冷年内销\n出货 9829 万台。\n\n国补退坡：限 1 级\n能效、补贴 15%、\n每件不超 1500 元，\n品类由 12 类收到 6 类。",
         "叠加", "台风降雨偏多，\n看天吃饭的生意。"),
        ("成本端", RED, "涨一两百",
         "铜占整机成本\n两到三成。\n\n铜每涨 1 万元/吨，\n单台成本加\n200—300 元。\n\n9 月铜价破 11 万。",
         "对冲", "大厂长协锁六成\n以上用量，\n小厂只能现货。"),
        ("库存端", TEAL, "5623 万台",
         "渠道库存同比\n+11%。\n\n压货速度\n快于零售速度，\n货都压在\n经销商手里。",
         "信号", "10 月排产\n首次转正，\n去库存接近尾声。"),
    ], y=0.190, h=0.500, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三层承压")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
