# -*- coding: utf-8 -*-
"""《11 家逆变器厂集体提价，七家龙头利润反而掉了 24%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "逆变器的四个数",
        "2026 年三季报与提价",
        source="来源：证券时报（2026-11-04）、中研网、中国报告大厅。",
        punch="量增、价跌、毛利掉——最典型的一年。",
        foot="说明：提价与利润为公告及媒体口径，装机为行业统计。")

    kpi_row(ax, [
        ("提价幅度", "5%-15%", "9 月以来六家先后上调", RED),
        ("七家净利", "-24%", "前三季合计 117.81 亿元", NAVY),
        ("储能毛利率", "21%", "阳光电源二季度还是 34%", TEAL),
        ("欧洲本土产能", "95GW", "同期国内装机 -54%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么提价反而救不了利润", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("需求", "1—9 月国内光伏新增装机 110.83GW，同比 −54%"),
        ("成本", "IGBT 占成本 20%—30%，铜铝磁材同步上涨"),
        ("价格", "欧洲 9 月 20kW 以上逆变器价格仍在下跌"),
        ("分化", "户储净利率 24.85%，微逆单价跌约 30%"),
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
        "毛利率",
        "从 34% 掉到 21%",
        source="来源：证券时报（2026-11-04）、中研网（2026-12-18）。",
        punch="行业盈亏平衡线在 30%。",
        foot="说明：储能毛利率为阳光电源口径，行业低位为部分企业口径。")

    vbars(ax, [
        ("储能毛利率\nQ2（%）", 34, SLATE),
        ("储能毛利率\nQ3（%）", 21, RED),
        ("行业低位\n（%）", 18.1, NAVY),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=40.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "碳酸锂涨价一项，就让三季度储能成本增加约 6 个百分点", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条为毛利率口径，柱高按 40 归一；行业盈亏线约 30%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_毛利率")


def fig3():
    fig, ax = page(
        "三条路",
        "同一个行业，三种日子",
        source="来源：公开财报与行业资料整理。",
        punch="差别不在技术，在客户。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("户储", NAVY, "赚溢价",
         "德业 Q3\n营收 +97%。\n\n净利率\n24.85%。\n\n海外家庭\n\n愿意为品牌\n和安装付钱。",
         "客户", "有溢价的\n客户。"),
        ("大储", RED, "量增利薄",
         "阳光储能\n出货 +43%。\n\n毛利率\n34%→21%。\n\n碳酸锂一涨，\n\n成本就上来。",
         "客户", "按招标价\n算账。"),
        ("微逆", TEAL, "价格战",
         "禾迈亏 2.82 亿，\n\n昱能亏 1.98 亿。\n\n微逆单价\n\n同比跌约 30%。\n\n出货回来\n\n也补不上价。",
         "处境", "越小越\n没有定价权。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三条路")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
