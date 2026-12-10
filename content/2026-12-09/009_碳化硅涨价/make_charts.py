# -*- coding: utf-8 -*-
"""《衬底从七千一降到四千二，碳化硅反而涨价了》配套图表

事实口径：
  · 6 英寸衬底 2020 约 7100 元/片 → 2024 约 4200 元/片；外延 11400 → 7300。
  · 2026Q2 末 6 寸片 200—300 美元/片，300 美元已属台厂成本线。
  · 衬底 47% + 外延 23% ≈ 器件成本 70%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "四年跌了四成，然后停住了",
        "6 英寸 SiC 衬底均价（元/片）",
        source="来源：Omdia，经国金证券 2026-12-09 引述。",
        punch="300 美元已是台厂成本线——降不动了，不是不想降。",
        foot="说明：为主流规格区间均价，不同电阻率与缺陷等级差异很大。")

    hbars(ax, [
        ("2020 年", 7100, GRAY),
        ("2024 年", 4200, RED),
    ], x_right=0.800, y_top=0.690, step=0.110, bar_h=0.070,
        value_fmt="{:,.0f}", label_size=9.2, value_size=11.5, scale=7100)

    kpi_row(ax, [
        ("跌幅", "约 41%", "7100 → 4200", RED),
        ("2026Q2 报价", "200—300 美元", "6 寸片", NAVY),
        ("台厂成本线", "300 美元", "已贴近", TEAL),
        ("器件均价", "3—10 元", "2022 年为 4—20 元", SLATE),
    ], x0=0.050, y=0.220, w_each=0.216, h=0.150, gap=0.024)

    save(fig, "图1_衬底价格")


def fig2():
    fig, ax = page(
        "成本一半压在长晶体上",
        "SiC 功率器件成本结构（%）",
        source="来源：弗若斯特沙利文，经国金证券 2026-12-09 引述。",
        punch="衬底 47%、外延 23%——这两件事最难降。",
        foot="说明：为行业平均口径，不同器件类型与电压等级差异较大。")

    hbars(ax, [
        ("衬底", 47, RED),
        ("外延", 23, NAVY),
        ("其余环节", 30, GRAY),
    ], x_right=0.800, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}%", label_size=9.0, value_size=11.0, scale=47.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "长晶体难在哪", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("晶型要纯", "SiC 有多种晶型，只有 4H 适合做功率器件，混了就废。"),
        ("微管要少", "一根微管可能让整片晶圆上的几十颗芯片失效。"),
        ("位错要低", "影响载流子迁移率，进而影响导通电阻。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_成本结构")


def fig3():
    fig, ax = page(
        "从跌不动到涨价",
        "四个信号依次出现",
        source="来源：花旗研报 2026-12-02；公司公开信息。",
        punch="产能订单比 1:1.5，意味着三分之一的订单排不进去。",
        foot="说明：产能订单比与出货量为企业披露口径，不代表全行业。")

    flow(ax, [
        ("价格企稳", "2026Q1\n跌不动了", GRAY),
        ("缺口拉大", "产能订单比\n1:1.3 到 1:1.5", NAVY),
        ("交期延长", "从两周\n拉到一个月", RED),
        ("报价上调", "挑紧急单\n与锁产能客户", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "这一轮涨价为什么更持久", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("上一轮", "缺货涨价，供给跟不上，产能一放就回落。"),
        ("这一轮", "供给出清后的修复，涨得慢但更稳。"),
        ("天花板在哪", "硅基 IGBT 的成本——SiC 涨太狠，客户就退回去。"),
        ("所以", "替代品定价：价格上限不是自己的成本，是对手的价格。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.176, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_三个信号")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
