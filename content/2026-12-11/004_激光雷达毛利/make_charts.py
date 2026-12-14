# -*- coding: utf-8 -*-
"""《激光雷达跌到一千块，一家毛利 41% 一家 3.7%》配套图表

事实口径：
  · 2026Q3 速腾 ASP 1068 元（同比 -49%），禾赛 ASP 1334 元（同比 -25%）。
  · 禾赛单季毛利率 41%；速腾 3.68%（含 1.19 亿拨备），剔除后 21.3%。
  · 128 线 1400—3000 元，192 线 3000—5000 元，896 线综合成本约 6000 元。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, vbars, hbars)


def fig1():
    fig, ax = page(
        "两个单价，两个毛利",
        "2026 年三季度激光雷达的四个数",
        source="来源：德意志银行《中国激光雷达月度监测》2026-12-02；腾讯新闻 2026-12-08。",
        punch="同样的价格，同样的市场，毛利差 20 个点。",
        foot="说明：ASP 为综合均价，受产品结构影响，不等于单款降价幅度。")

    kpi_row(ax, [
        ("单价（速腾）", "1068 元", "同比 -49%，历史最低", SLATE),
        ("单价（禾赛）", "1334 元", "同比 -25%", NAVY),
        ("毛利率（禾赛）", "41%", "单季水平", RED),
        ("毛利率（速腾）", "3.68%", "剔除拨备后 21.3%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "三年，从一万到一千", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("2023 年", "车规级单价 1 万元以上，只有 30 万元以上车型才用得起。"),
        ("2024 年", "新品把目标定价压到 200 美元以下，参考价约 1500 元。"),
        ("2026 年", "主流批量价 1400—2000 元，三季度综合单价跌破 1100 元。"),
        ("一句话", "量在爆炸、价在崩，这是标准件化的典型特征。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_两个单价两个毛利")


def fig2():
    fig, ax = page(
        "毛利率的差",
        "同一个季度，两家企业的毛利率（%）",
        source="来源：腾讯新闻 2026-12-08 引两家公司三季报。",
        punch="差的那 20 个点，在一颗自研芯片上。",
        foot="说明：速腾 3.68% 含 1.19 亿元一次性拨备，剔除后为 21.3%。")

    vbars(ax, [
        ("禾赛", 41.0, RED),
        ("速腾（剔除拨备）", 21.3, NAVY),
    ], x0=0.150, base_y=0.385, max_h=0.275, width=0.150, gap=0.120,
        scale=41.0, label_size=8.6, value_size=13.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "芯片化到底省了什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "把测距计时、信号放大、处理集成进一颗自研 SoC：元件数少了、装配工位少了、器件匹配误差没了、改设计改的是自己的芯片。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_毛利率的差")


def fig3():
    fig, ax = page(
        "三个规格的价",
        "不同线数的批量采购价（元）",
        source="来源：腾讯新闻 2026-12-08 引供应链与机构估算。",
        punch="越贵越有人买，因为长尾场景只有高线数能处理。",
        foot="说明：为批量采购价与综合成本估算，不同客户差异较大。")

    hbars(ax, [
        ("128 线", 1400, GRAY),
        ("192 线", 3000, NAVY),
        ("896 线", 6000, RED),
    ], x_right=0.800, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}", label_size=8.6, value_size=9.4, scale=6000.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "为什么主流还是 128 和 192", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("够用", "高速跟车、城区避让，百线级已能提供相当丰富的感知信息。"),
        ("不够用", "远距离小障碍、低反射率目标，要靠 896 线甚至千线级。"),
        ("约束", "感知信息多了，还要整车算力与算法验证一起跟上。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_三个规格的价")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
