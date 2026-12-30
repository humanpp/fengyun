# -*- coding: utf-8 -*-
"""《什么电池才算固态：120℃烘6小时，失重不能超0.5%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "什么电池才算「固态」：三个指标、一个日期",
        source="来源：同花顺（2026-12-26）、GB/T 48093.1-2026。",
        punch="0.5% 的失重率，是一把新尺子。",
        foot="说明：标准为 2026 年 8 月发布、2028 年 1 月 1 日实施。")

    kpi_row(ax, [
        ("失重率上限", "0.5%", "120℃ 真空烘 6 小时后", RED),
        ("液态电解质占比", "5%", "低于 5% 才算固态电池", NAVY),
        ("烘烤条件", "120℃", "真空环境，静置 6 小时", SLATE),
        ("新国标实施日", "2028-01-01", "术语和分类标准实施", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "三档分类与 16 个月的时间差", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("分类", "液态电解质 >20% 液态；5%—20% 混合固液；<5% 且失重≤0.5% 固态"),
        ("测试", "电池单体 120℃ 真空静置 6 小时，破口无液体渗出，计算失重率"),
        ("税收", "固态电池免税自 2026-09-01 起；锂电消费税 2026-09-01 起 2%"),
        ("空窗", "免税已执行、判定标准 2028-01-01 才生效，中间间隔 16 个月"),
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
        "失重率门槛",
        "同一测试条件（120℃ 真空 6 小时）下的失重率上限（%）",
        source="来源：同花顺（2026-12-26）、GB/T 48093.1-2026。",
        punch="团标 1.0%，国标 0.5%：门槛收紧一倍。",
        foot="说明：2025 年 5 月团体标准 1%；2026 年 8 月国家标准 0.5%。")

    vbars(ax, [
        ("2025 年团标", 1.0, SLATE),
        ("2026 年国标", 0.5, RED),
    ], x0=0.240, base_y=0.385, max_h=0.275, width=0.200, gap=0.180,
        scale=1.0, label_size=8.8, value_size=11.5, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "团标 1.0% → 国标 0.5%：要叫「固态」，液体残留得更少",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "测试条件：120℃ 真空静置 6 小时、破口检查无液体渗出、计算失重率。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_失重率门槛")


def fig3():
    fig, ax = page(
        "三层账",
        "标准、税收、产业：三条线的时间表",
        source="来源：同花顺、国信证券、中信建投（2026-12-26）。",
        punch="政策先跑，标准慢一步，产业在中间赶路。",
        foot="说明：为政策与产业分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("标准", NAVY, "2028-01-01",
         "液态电解质占比\n>20%：液态；\n5%—20%：混合\n固液；\n<5% 且失重率\n≤0.5%：固态；\n120℃ 真空\n6 小时；\n国标 2028 年\n1 月 1 日实施。",
         "三档分类", "2028 年实施"),
        ("税收", RED, "2026-09-01",
         "固态电池免征\n消费税至 2028\n年 12 月 31 日；\n锂电池 2026 年\n9 月 1 日起按\n2% 征收，2027\n年 9 月 1 日\n起 4%；半固态\n不在免税范围。",
         "16 个月空窗", "政策先行"),
        ("产业", TEAL, "20+ 条",
         "宁德时代 2.61\n亿元 250MWh\n中试线，20Ah\n电芯试产；\n国轩良率 90%、\n2GWh 量产线\n启动；比亚迪\n2027 年限量、\n2030 年大规模；\n中试线超 20 条。",
         "中试 20+", "量产未至"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
