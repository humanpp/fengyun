# -*- coding: utf-8 -*-
"""《VC 从 4.5 万涨到 23 万，电解液里 1% 的添加剂最赚钱》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "VC 的四个数",
        "2026 年添加剂的行情",
        source="来源：电池材料网、证券日报（2026-08）、华盛锂电三季报。",
        punch="用量只有 1%—3%，却决定电解液能不能用。",
        foot="说明：价格为市场均价口径，企业业绩为单季或累计口径。")

    kpi_row(ax, [
        ("VC 现价", "23万元/吨", "2026 年 8 月均价", RED),
        ("2025 年 7 月", "4.5万元", "行业底部", NAVY),
        ("华盛 Q3 净利", "+800%", "单季 3.13 亿元", TEAL),
        ("占电解液质量", "1%-3%", "用量最小、作用最核心", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么这一小瓶东西最紧", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("过去", "2022—2024 年价格跌到 4.5 万，三年没人愿意扩产"),
        ("现在", "2025 年底国内 VC 产能约 10 万吨，审批严、扩产慢"),
        ("需求", "2026 年全球锂电池 3,065GWh 同比 +30%，储能拉需求"),
        ("结果", "2026 年 8 月 23 万元/吨，同比涨约 400%"),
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
        "VC 价格",
        "从底部涨了四倍多",
        source="来源：电池材料网（2026-08）。",
        punch="跌到没人愿意做，才会开始下一轮。",
        foot="说明：市场均价，单位万元/吨；2026 年 5 月曾回落至 14 万元。")

    vbars(ax, [
        ("2025 年 7 月\n（万元/吨）", 4.5, SLATE),
        ("2025 年 11 月\n（万元/吨）", 17, NAVY),
        ("2026 年 8 月\n（万元/吨）", 23, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=26.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "中间在 2026 年 5 月回落到 14 万元，6 月起重新上涨", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条为市场均价，柱高按 26 归一；FEC 同日约 8.4 万元/吨。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_价格曲线")


def fig3():
    fig, ax = page(
        "三方账本",
        "谁最被动",
        source="来源：公开报道与行业资料整理。",
        punch="主盐过剩的时候，添加剂在赚钱。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("添加剂厂", NAVY, "量价齐升",
         "华盛 Q3\n净利 3.13 亿，\n\n同比 +800%。\n\n富祥前三季\n净利 +658%—\n\n785%。\n\n产能利用率\n98.41%。",
         "位置", "最紧的那一环，\n就有定价权。"),
        ("电解液厂", RED, "被夹中间",
         "主盐六氟\n过剩打价格战。\n\n添加剂却\n\n涨到 23 万。\n\n两头一挤，\n\n毛利被压薄。",
         "处境", "两头受压，\n只能跟随。"),
        ("电池厂", TEAL, "必须接受",
         "添加剂占比\n只有 1%—3%。\n\n但少了它，\n\n循环寿命\n就过不去。\n\n涨价再高\n也得买。",
         "应对", "签长约，\n留备选。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三方账本")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
