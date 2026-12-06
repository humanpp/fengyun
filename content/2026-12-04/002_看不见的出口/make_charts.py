# -*- coding: utf-8 -*-
"""《2.5 万亿的出口装不进集装箱，卖的是什么》配套图表

事实口径（商务部服贸司 2026-12-03 发布，经光明日报/经济日报/中国证券报 2026-12-04 报道）：
  · 1—10 月服务进出口 63993.9 亿元 +8.7%；出口 25217.7 亿 +14%；进口 38776.2 亿 +5.5%。
  · 逆差 13558.5 亿元，同比缩小 1086.6 亿元。
  · 运输 14531.1 亿 +36.9%（出口 5419.3 +31.5%，进口 9111.8 +40.3%）。
  · 知识密集型出口 13487.8 亿 +10.9%，占服务出口 53.5%。
  · 个人文娱出口 +68.4%；保险和养老金出口 +54.2%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "三笔账，一个方向",
        "1—10 月服务贸易：出口跑得比进口快",
        source="来源：商务部服贸司 2026-12-03，经光明日报、中国证券报 2026-12-04 报道。",
        punch="逆差收窄，不是因为进口变少。",
        foot="说明：金额为人民币计价，1—10 月累计，国际收支口径。")

    kpi_row(ax, [
        ("服务进出口总额", "6.40万亿", "1—10 月，+8.7%", NAVY),
        ("其中出口", "2.52万亿", "同比 +14.0%", TEAL),
        ("逆差收窄", "1086.6亿", "同比缩小", RED),
    ], x0=0.045, y=0.590, w_each=0.270, h=0.150, gap=0.030)

    card(ax, 0.045, 0.320, 0.900, 0.195, LIGHT, face="white")
    ax.text(0.068, 0.482, "收窄的原因是「出口更快」，不是「进口更少」",
            fontsize=8.6, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.464, 0.464], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.424, "出口 +14.0%　　进口 +5.5%　　两者相差 8.5 个百分点",
            fontsize=8.4, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "进口仍在增长，逆差却被压下来——差别全在出口这一侧。",
            fontsize=7.8, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_三笔账")


def fig2():
    fig, ax = page(
        "增速榜：谁在长新芽，谁在撑大盘",
        "2026 年 1—10 月同比增速（%）",
        source="来源：商务部服贸司 2026-12-03 发布。",
        punch="跑得最快的那两项，基数都还很小。",
        foot="说明：文娱、保险两项为知识密集型服务下的细分项，绝对额远小于运输。")

    hbars(ax, [
        ("个人文娱服务出口", 68.4, TEAL),
        ("保险和养老金出口", 54.2, TEAL),
        ("运输服务进口", 40.3, SLATE),
        ("运输服务出口", 31.5, SLATE),
        ("服务出口（整体）", 14.0, NAVY),
        ("知识密集型出口", 10.9, NAVY),
    ], x_right=0.820, y_top=0.755, step=0.088, bar_h=0.056,
        value_fmt="+{:.1f}%", label_size=8.4, value_size=9.4, scale=68.4)

    save(fig, "图2_增速榜")


def fig3():
    fig, ax = page(
        "运费记在另一本账上",
        "货物出口与运输逆差，是两件事",
        source="来源：商务部服贸司 2026-12-03 发布；海关总署货物贸易数据。",
        punch="运力的大头在境外，运费就记在中国的服务进口里。",
        foot="说明：运输逆差 = 运输服务进口 9111.8 亿 − 出口 5419.3 亿。")

    flow(ax, [
        ("货物出海", "货值记出口\n世界第一", SLATE),
        ("船东收钱", "运力多在\n境外班轮公司", NAVY),
        ("记服务进口", "9111.8 亿元\n运输出口仅 5419.3 亿", RED),
        ("运输逆差", "3692.5 亿元\n反被运价推高", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "一个常被搞混的地方", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("两本账", "货值是货物贸易，运费是服务贸易，分开统计。"),
        ("谁收钱", "船上挂谁的旗、船东是谁，运费就记在谁那里。"),
        ("为何扩大", "运价上涨时，基数更大的进口侧绝对额涨得更多。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.186, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_钱怎么走")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
