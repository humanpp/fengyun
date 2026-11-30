# -*- coding: utf-8 -*-
"""
《出厂价格跌到 46.3：东西在变便宜，生意在变难》配套图表

事实口径（国家统计局 2026-11-30）：
  · 制造业 PMI 49.4%（+0.1）；生产 50.5%（+0.7）；新订单 49.4%（持平）；
    原材料库存 47.8%（-0.6）；从业人员 48.3%（-0.1）；配送 50.1%（-0.1）。
  · 购进价格 49.5%（-7.3）；出厂价格 46.3%（-5.4）。
  · 高技术 50.9%（连续 22 个月扩张）、装备 50.3%、消费品 49.3%、高耗能 47.5%。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, hbars, columns, flow)


def fig1():
    fig, ax = page(
        "五个数，看清一件事",
        "生产在扩张，订单和用人在收缩",
        source="来源：国家统计局 2026-11-30 发布。50 为荣枯线，高于为扩张、低于为收缩。",
        punch="生产在扩张，需求在收缩——这是「以价换量」的前兆。",
        foot="事实来源：生产 50.5%、新订单 49.4%、原材料库存 47.8%、"
             "从业人员 48.3%、供应商配送 50.1%。")

    data = [
        ("生产", 50.5, TEAL),
        ("供应商配送", 50.1, TEAL),
        ("新订单", 49.4, RED),
        ("从业人员", 48.3, RED),
        ("原材料库存", 47.8, RED),
    ]
    base_y = 0.340
    max_h = 0.290
    span = 6.0          # 45 → 51 映射
    w = 0.130
    gap = 0.055
    x = 0.075
    y50 = base_y + max_h * (50 - 45) / span

    for name, val, color in data:
        h = max_h * (val - 45) / span
        ax.add_patch(__import__("matplotlib").patches.Rectangle(
            (x, base_y), w, h, facecolor=color, edgecolor=color,
            linewidth=1.0, zorder=3))
        ax.text(x + w / 2, base_y + h + 0.014, "%.1f" % val, fontsize=10.0,
                color=color, weight="bold", ha="center", va="bottom", zorder=6)
        ax.text(x + w / 2, base_y - 0.030, name, fontsize=7.6, color=DARK,
                ha="center", va="top")
        x += w + gap

    ax.plot([0.060, x - gap + 0.020], [y50, y50], color=SLATE,
            linewidth=1.2, linestyle="--", zorder=5)
    ax.text(0.060, y50 + 0.016, "荣枯线 50", fontsize=7.4, color=SLATE,
            ha="left", va="bottom", zorder=6)

    card(ax, 0.045, 0.185, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.222, "生产 50.5 与订单 49.4 的落差，说明产出的东西没被订单完全消化。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图1_五个分类指数")


def fig2():
    fig, ax = page(
        "两个价格指数，同时往下",
        "成本降 7.3，售价降 5.4——让利让在了利润上",
        source="来源：国家统计局 2026-11-30 发布。降幅为环比上月的百分点变化。",
        punch="成本下来了，但售价下得更快，差额被竞争吃掉。",
        foot="事实来源：主要原材料购进价格 49.5%（降 7.3 个百分点）；"
             "出厂价格 46.3%（降 5.4 个百分点）。")

    card(ax, 0.045, 0.470, 0.400, 0.200, SLATE, lw=1.3)
    ax.text(0.070, 0.628, "购进价格（成本端）", fontsize=8.4, color=SLATE,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.070, 0.565, "49.5", fontsize=30.0, color=SLATE,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.070, 0.505, "单月降 7.3 个百分点", fontsize=7.6, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.545, 0.470, 0.400, 0.200, RED, lw=1.3)
    ax.text(0.570, 0.628, "出厂价格（售价端）", fontsize=8.4, color=RED,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.570, 0.565, "46.3", fontsize=30.0, color=RED,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.570, 0.505, "单月降 5.4 个百分点", fontsize=7.6, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.045, 0.300, 0.900, 0.135, LIGHT, face="white")
    ax.text(0.068, 0.400, "为什么售价降得比成本更快", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.358, "新订单 49.4，需求不足。需求不足的时候，企业能做的只有降价。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.322, "这也是「量在走、价在跌」的完整链条。",
            fontsize=7.8, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图2_两个价格指数")


def fig3():
    fig, ax = page(
        "同一个 49.4，不同的处境",
        "高技术制造业已经连续 22 个月扩张",
        source="来源：国家统计局 2026-11-30 发布。",
        punch="「制造业不景气」对不同行业的意义完全不同。",
        foot="事实来源：高技术制造业 50.9%、装备制造业 50.3%、消费品行业 49.3%、"
             "高耗能行业 47.5%。")

    rows = [
        ("高技术制造业", 50.9, "连续 22 个月扩张", TEAL),
        ("装备制造业", 50.3, "高于总体水平", TEAL),
        ("消费品行业", 49.3, "升 0.5，仍在收缩区间", SLATE),
        ("高耗能行业", 47.5, "升 0.2，改善但偏弱", RED),
    ]
    y = 0.670
    for name, val, note, color in rows:
        card(ax, 0.045, y - 0.078, 0.900, 0.092, color, lw=1.1)
        ax.text(0.070, y - 0.032, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.320, y - 0.032, "%.1f" % val, fontsize=12.0, color=color,
                weight="bold", ha="left", va="center", zorder=7)
        ax.text(0.440, y - 0.032, note, fontsize=7.4, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.090

    card(ax, 0.045, 0.215, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.252, "按规模看：大型 49.6（降 0.6）、中型 49.8（升 1.4）、小型 47.8（升 0.3）。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_行业分化")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
