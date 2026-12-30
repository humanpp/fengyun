# -*- coding: utf-8 -*-
"""《云南只剩13台炉子在转，工业硅开工率跌到5%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "四个数",
        "工业硅：西南熄火，成本托底",
        source="来源：光大期货（2026-12-21）、硅业在线（2026-12-22）、上海金属网（2026-12-24）。",
        punch="供给缩了两成多，价格还趴在成本线。",
        foot="说明：开工率为样本企业口径，价格为期货收盘与现货报价。")

    kpi_row(ax, [
        ("工业硅期货", "8,400 元", "每吨，12 月 24 日收盘", NAVY),
        ("全国开炉率", "25%", "在产炉子 190 台", SLATE),
        ("云南四川在产", "13 台", "开工率 5.00%", RED),
        ("周度产量", "7.08 万吨", "环比 -2,370 吨", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么减了产，价格还起不来", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("西南", "枯水期电价高，云南、四川在产仅 13 台，开工率 5.00%（周内云南关停 4 台）"),
        ("新疆", "在产 117 台、开工率 53.18%，周内新开 3 台，低成本产能对冲西南减量"),
        ("需求", "多晶硅周产 1.8 万吨、开工率降至 30% 以下；有机硅单体开工约 66%"),
        ("成本", "金属硅价格已处行业成本以下，厂家低价惜售、挺价意愿强"),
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
        "开工率",
        "各区域工业硅开炉率（%）",
        source="来源：光大期货（2026-12-21）。",
        punch="新疆一半在开，云南只剩 5%。",
        foot="说明：为样本企业开炉率口径，与产能利用率略有差异。")

    hbars(ax, [
        ("新疆", 53.18, NAVY),
        ("西北", 51.72, SLATE),
        ("全国", 25.00, TEAL),
        ("云南四川", 5.00, RED),
    ], x_right=0.860, y_top=0.740, step=0.076, bar_h=0.058,
        scale=60.0, label_size=9.0, value_size=9.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.420, "全国在产 190 台（-3）：新疆 117 台、西北 60 台、云南四川 13 台",
            fontsize=8.4, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.378, "周内新疆新开 3 台、云南关停 4 台、内蒙关停 2 台；周产 7.08 万吨，环比 -2,370 吨。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.338, "新疆煤电成本低，价格一反弹复产最快；西南水电枯水期电价高，成本顶穿售价。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.305, "“工业硅看云南，价格看新疆”：云南决定底，新疆决定高度。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_区域开工")


def fig3():
    fig, ax = page(
        "三层账",
        "电、炉子、下游：谁在决定价格",
        source="来源：光大期货、华泰期货、硅业在线（2026-12）。",
        punch="底是电，顶是需求。",
        foot="说明：为产业链分工描述，不指向具体企业。")

    columns(ax, [
        ("西南", NAVY, "枯水期",
         "云南、四川靠水电；\n枯水期电价高，工\n业硅电耗大，成本\n顶穿售价；在产\n13 台、开工率\n5.00%，周内云\n南关停 4 台；低\n价惜售、挺价意\n愿强。",
         "季节开关", "一到枯水期\n就熄火。"),
        ("新疆", RED, "在复产",
         "煤电成本低，丰枯\n都能开；在产 117\n台、开工率\n53.18%，周内新\n开 3 台；报价通\n氧 553# 8,450—\n8,600 元/吨，是\n全国价格低点；\n减量被对冲。",
         "边际供给", "它一复产，\n价格就难涨。"),
        ("下游", TEAL, "没增量",
         "多晶硅周产 1.8\n万吨、开工率降\n至 30% 以下，12\n月产量约 8.2 万\n吨；有机硅单体\n开工约 66%；铝\n合金需求走弱；\n月需求约 33.12\n万吨，缺口约\n1.71 万吨。",
         "需求弱", "缺口不大，\n顶部压住。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
