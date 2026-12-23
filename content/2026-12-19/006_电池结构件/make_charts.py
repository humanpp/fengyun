# -*- coding: utf-8 -*-
"""《电池壳只占成本 4%，铝价一涨毛利率就掉 2 个点》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "电池壳的四个数",
        "2026 年上半年结构件",
        source="来源：雪球、OFweek、三个皮匠报告（2026）。",
        punch="成本占 4%，良率影响 100%。",
        foot="说明：毛利率与份额为财报与行业调研口径。")

    kpi_row(ax, [
        ("占电池成本", "4%", "单 GWh 价值约 0.4 亿元", SLATE),
        ("铝材占壳体成本", "42.6%", "最大单一成本项", RED),
        ("科达利 H1 毛利率", "20.7%", "同比 −2.15 个点", NAVY),
        ("换供应商认证", "12-18个月", "进去了就不太换", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么一个 4% 的部件能拖累毛利", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("成本", "铝材占 42.6%，加工只占 18.4%，涨价躲不开"),
        ("传导", "电池厂不让涨价，铝价却按月变，毛利被夹中间"),
        ("壁垒", "良率 98% 对 90%，认证要 12—18 个月"),
        ("增量", "储能电池上半年出货 507.8GWh，同比 +97.5%"),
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
        "一只铝壳的成本",
        "铝材拿走四成多",
        source="来源：三个皮匠报告《铝电池壳行研报告》（2026）。",
        punch="赚的不是加工费，是良率。",
        foot="说明：成本结构占比，单位 %；其余为模具折旧、检测与人工能耗。")

    vbars(ax, [
        ("铝材\n（%）", 42.6, RED),
        ("加工焊接\n（%）", 18.4, NAVY),
        ("表面处理\n（%）", 9.8, TEAL),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=48.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "铝材 42.6%、加工 18.4%、表面处理 9.8%、模具 6.7%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条为成本结构占比，柱高按 48 归一；检测与良率损耗 6.9%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_成本结构")


def fig3():
    fig, ax = page(
        "三类角色",
        "谁硬，谁软",
        source="来源：公开财报与行业资料整理。",
        punch="成本占比小，不等于说话有分量。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("头部厂", NAVY, "良率 98%",
         "产能利用率\n\n82%—91%。\n\n毛利率 20%\n上下。\n\n客户换它\n\n要认证\n12—18 个月。",
         "壁垒", "良率就是\n毛利。"),
        ("中小厂", RED, "利用率不足 60%",
         "毛利率\n\n约 15%。\n\n铝价一涨，\n\n没有议价权。\n\n只能接\n二线电池厂的\n\n就近配套。",
         "处境", "先活下来，\n再谈份额。"),
        ("电池厂", TEAL, "占成本只 4%",
         "压价压得狠，\n\n但不轻易换。\n\n储能订单\n翻倍增长，\n\n壳体更大、\n\n更厚、\n值更高。",
         "算盘", "要稳定，\n也要便宜。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三类角色")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
