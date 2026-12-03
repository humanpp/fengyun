# -*- coding: utf-8 -*-
"""
《500 强的营收几乎没涨，研发投入占比却创了新高》配套图表

事实口径（2026 中国企业 500 强榜单，经陆家嘴财经早餐 2026-12-01 引述）：
  · 营收 110.48 万亿元、同比 +0.3%；资产总额 505.63 万亿元、+9.72%。
  · 研发总费用 1.95 万亿元，占营收 2.02%，为 2002 年以来最高值。
  · 营收超千亿企业 275 家，较上年增 8 家。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "三个数字，三个方向",
        "规模停滞、资产扩张、研发加码",
        source="来源：2026 中国企业 500 强榜单，经陆家嘴财经早餐 2026-12-01 引述。",
        punch="蛋糕没变大，但切给「未来」的那一块变大了。",
        foot="事实来源：营收 +0.3%；资产 +9.72%；研发强度 2.02%（2002 年以来最高）。")

    rows = [
        ("营业收入", "+0.3%", "110.48 万亿元，基本原地踏步", SLATE),
        ("资产总额", "+9.72%", "505.63 万亿元，投入在前", NAVY),
        ("研发强度", "2.02%", "2002 年以来最高值", RED),
    ]
    y = 0.660
    for name, val, note, color in rows:
        card(ax, 0.045, y - 0.104, 0.900, 0.116, color, lw=1.2)
        ax.text(0.070, y - 0.046, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.230, y - 0.046, val, fontsize=16.0, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.430, y - 0.046, note, fontsize=7.4, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.132

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "营收超千亿企业 275 家，较上年增 8 家——头部仍在扩容，但整体增速停了。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图1_三个增速")


def fig2():
    fig, ax = page(
        "2.02% 的意义在「位置」",
        "不是数字大，是它到了二十年来的最高点",
        source="来源：2026 中国企业 500 强榜单。行业差异很大，不可跨行业直接比较。",
        punch="在营收几乎不增的情况下研发强度还能创新高，说明绝对额在增加。",
        foot="说明：研发强度为研发费用与营业收入之比，行业间合理区间差异显著。")

    flow(ax, [
        ("营收不增", "0.3%\n蛋糕没变大", GRAY),
        ("研发加码", "强度 2.02%\n绝对额上升", NAVY),
        ("两种动因", "被迫转型＋\n有能力投入", TEAL),
        ("指向未来", "产品力与\n技术含量", RED),
    ], y=0.590, x0=0.045, w=0.200, h=0.140, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "资产涨了 9.72%，怎么理解", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("可能来源", "产能投资、并购、资产重估，公开数据未细分。"),
        ("含义", "资产增长快于营收，通常意味着「投入在前、产出在后」。"),
        ("关键", "钱投出去了，什么时候能挣回来——这是要观察的。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_研发强度的位置")


def fig3():
    fig, ax = page(
        "从「做大」到「做厚」",
        "这个转向，对普通人意味着什么",
        source="来源：基于公开信息的产业推演。",
        punch="头部变强、尾部变弱，是集中度提升的另一种表现。",
        foot="说明：本图为影响面的定性分析，不构成就业或投资建议。")

    rows = [
        ("就业结构", "研发岗位需求上升，生产与销售类增量有限。", NAVY),
        ("产品变化", "更好的性能与更多的功能，但传导需要时间。", TEAL),
        ("工资分化", "研发岗议价能力上升，重复性岗位压力增加。", RED),
        ("集中度", "500 强研发上去了，大量中小企业可能跟不上。", SLATE),
    ]
    y = 0.700
    for name, note, color in rows:
        card(ax, 0.045, y - 0.090, 0.900, 0.100, color, lw=1.1)
        ax.text(0.070, y - 0.040, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.215, y - 0.040, note, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.112

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "研发投入效率、500 强结构是否优化、中小企业怎么办——三个观察点。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_从做大到做厚")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
