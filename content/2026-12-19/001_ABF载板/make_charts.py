# -*- coding: utf-8 -*-
"""《ABF 载板排到 16 个月，一颗 AI 芯片的底板卡在日本膜上》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "一块板子的四个数",
        "2026 年 ABF 载板的供需缺口",
        source="来源：SemiAnalysis（2026-08）、高盛研报（2026）、电子技术应用。",
        punch="最紧的那一段，永远只有一家。",
        foot="说明：交期与缺口率为机构口径，不同机构有差异。")

    kpi_row(ax, [
        ("载板交期", "16个月", "2025 年初是 6—8 个月", RED),
        ("味之素份额", "95%", "ABF 膜一家供应", NAVY),
        ("国产自给率", "<5%", "高端膜还在验证", TEAL),
        ("膜年内涨幅", "30%—50%", "现货单季涨超 20%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么一块板子会卡住整颗芯片", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("为什么紧", "AI 芯片面积、层数翻倍，单颗占用产线时间大增"),
        ("缺口", "2026 下半年约 8%—10%，2027 年 21%—34%"),
        ("扩产慢", "载板新厂两三年，味之素新厂 2032 年才投产"),
        ("国产", "华正 300 万平米、纽菲斯 100 万平米、宏昌 GBF"),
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
        "缺口率",
        "一年比一年大",
        source="来源：高盛研报（2026）。",
        punch="2028 年，近一半的载板需求没有着落。",
        foot="说明：缺口率为机构预测值，取区间中值，单位 %。")

    vbars(ax, [
        ("2026 下半年\n（%）", 9, SLATE),
        ("2027 年\n（%）", 27, NAVY),
        ("2028 年\n（%）", 46, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=50.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "载板 2026 年产能已全部锁定，交付周期 12—16 个月", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条取 8%—10%、21%—34%、42%—51% 的中值，柱高按 50 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_缺口一年比一年大")


def fig3():
    fig, ax = page(
        "三层卡点",
        "谁卡住谁",
        source="来源：公开报道与行业资料整理。",
        punch="板子的产能，被一层膜锁死。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("载板厂", NAVY, "产能被锁完",
         "2026 年\n产能全部\n\n被预定。\n\n交期 12—16\n个月。\n\n新厂两三\n年才量产。",
         "现状", "有产能\n就是话语权。"),
        ("上游膜", RED, "一家占九成五",
         "味之素独供\n\n90%—95%。\n\n部分产能\n订到 2027。\n\n扩产要等\n2032 年。",
         "命门", "膜决定\n板子有没有。"),
        ("国产膜", TEAL, "不到 5%",
         "华正 CBF、\n纽菲斯 NBF、\n\n宏昌 GBF、\n生益在验证。\n\n高端型号\n\n还没放量。",
         "进度", "先追中端，\n再攻高阶。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层卡点")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
