# -*- coding: utf-8 -*-
"""《新箱产量掉三成，造箱厂利润先掉了八成》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "三个数字",
        "产能是需求的两倍半",
        source="来源：中国集装箱行业协会 2026；中集集团半年报。",
        punch="集中度高只说明“少数人分蛋糕”，不说明“蛋糕大”。",
        foot="说明：产量为 TEU 口径；利用率按 2026 年预测需求测算。")

    kpi_row(ax, [
        ("全行业产能", "1,250 万", "标箱/年", NAVY),
        ("2026 产量", "450—500 万", "2025 年为 645 万", SLATE),
        ("产能利用率", "不足 40%", "按预测需求测算", RED),
        ("前三家份额", "约 75%", "中集约 40%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "量稳利崩", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("收入", "中集集装箱制造 219.20 亿元，同比 +0.85%。"),
        ("利润", "业务净利润 2.72 亿元，同比 −81.16%。"),
        ("销量", "干货箱 113.85 万 TEU，同比 +1.12%。"),
        ("解读", "量微增、价下跌，收入刚好持平，利润全被扣掉。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_三个数字")


def fig2():
    fig, ax = page(
        "连续四年下跌",
        "跌到倒挂",
        source="来源：中国集装箱行业协会；胜狮货柜 2025 年报。",
        punch="卖一个亏一个，但还得卖。",
        foot="说明：价格为工厂报价区间，随箱型、批量、钢材价格浮动。")

    vbars(ax, [
        ("2025 均价\n（千美元/TEU）", 1.752, GRAY),
        ("2026 新箱\n低端（千美元/20尺）", 2.30, NAVY),
        ("2026 新箱\n高端（千美元/20尺）", 4.00, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=4.5, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "2025 年底生产端出现价格倒挂：售价低于完全成本", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "胜狮 2025 年均价 1,752 美元/TEU，同比跌超 10%；2021 年高点不可复制。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_价格与成本")


def fig3():
    fig, ax = page(
        "滞后与放大",
        "运价涨，造箱未必好",
        source="来源：行业逻辑梳理 2026。",
        punch="运价紧的是船期，不是箱子。",
        foot="说明：链条为行业通行逻辑，各环节时滞 1—2 年不等。")

    columns(ax, [
        ("链条", NAVY, "五步",
         "贸易增长 →\n运力紧张 →\n运价上涨。\n\n船公司赚钱 →\n订船买箱。\n\n新船交付后\n运力过剩。",
         "特点", "造箱滞后\n1—2 年。"),
        ("2026", RED, "错位",
         "运价在涨，\n但原因是绕航、\n塞港、停航。\n\n箱子不缺，\n缺的是船期。",
         "结果", "运价涨了，\n造箱还在亏。"),
        ("出路", TEAL, "特种箱",
         "冷藏箱、储能箱、\n模块化数据中心箱。\n\n高毛利、\n非标准。\n\n用标准产能\n转非标。",
         "本质", "让自己\n不那么标准。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_滞后与放大")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
