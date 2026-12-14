# -*- coding: utf-8 -*-
"""《隔膜从 7 毛 4 涨到 8 毛 8，5 微米那档还缺 30 亿平米》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "两条工艺路线",
        "湿法占八成，干法守储能",
        source="来源：EVTank／中商产业研究院 2025—2026；三个皮匠报告。",
        punch="两条路线是分层共存，不是单向替代。",
        foot="说明：出货量为中国口径，含涂覆膜与否会造成口径差异。")

    hbars(ax, [
        ("湿法出货（亿平米）", 265.2, NAVY),
        ("干法出货（亿平米）", 63.3, TEAL),
        ("2026 预测总出货（亿平米）", 367.0, RED),
    ], x_right=0.780, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}", label_size=8.4, value_size=9.4, scale=400.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.418, "湿法占 80.7%，干法占 19.3%", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "湿法适配高能量密度三元与高端储能；干法的主场在铁锂和中低端储能。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "干法在储能领域应用占比已提升到 45% 左右。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图1_两条工艺路线")


def fig2():
    fig, ax = page(
        "价格修复，利润分层",
        "同一句“涨价了”，对不同企业意思不同",
        source="来源：星源材质深度报告、中信建投测算 2026。",
        punch="5 微米的溢价不是材料，是良率。",
        foot="说明：价格为基膜报价区间，涂覆膜溢价 30%—50%。")

    kpi_row(ax, [
        ("2024Q4 底", "0.74 元", "湿法基膜历史低位", GRAY),
        ("2026H1", "0.82—0.88", "累计涨约 15%", RED),
        ("5 微米溢价", "0.4—0.5 元", "每平米", NAVY),
        ("单平盈利", "0.21 元", "从 6—7 分抬上来", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "分层的三个位置", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("高端", "5 微米超薄、芳纶涂覆、固态骨架膜：供不应求。"),
        ("中端", "普通湿法基膜：价格修复，但产能仍大量闲置。"),
        ("低端", "普通干法：价格涨了，单平还在亏损边缘。"),
        ("成本", "PE 树脂 2026Q2 涨 20%—30%，二线被两头夹。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_价格修复")


def fig3():
    fig, ax = page(
        "一边过剩，一边缺货",
        "67.2% 的利用率，与 30 亿平米的缺口",
        source="来源：三个皮匠报告 2026；摩根大通、中信建投测算。",
        punch="“产能过剩”从来不是行业判断，是产品判断。",
        foot="说明：利用率为中国口径；缺口为机构测算，随排产变化。")

    columns(ax, [
        ("总量", GRAY, "67.2%",
         "中国口径\n产能利用率。\n\n全球口径\n约 78%。\n\n中低端产能\n大量闲置。",
         "含义", "普通产品\n在打价格战。"),
        ("结构", RED, "30—40 亿平",
         "5 微米以下\n全球缺口。\n\n客户排队，\n供给偏紧。\n\n溢价 0.4—0.5 元。",
         "含义", "高端产品\n在挑客户。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.440)

    save(fig, "图3_一边过剩一边缺货")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
