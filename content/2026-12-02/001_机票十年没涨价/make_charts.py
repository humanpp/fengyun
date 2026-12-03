# -*- coding: utf-8 -*-
"""
《机票十年没涨价，航油涨了 42%》配套图表

事实口径（第一财经 2026-12-02）：
  · 2026 年上半年国内三大航客公里收益基本停留在十年前水平。
  · 国内航线客公里收益较 15 年前下降超 20%。
  · 国泰海通研报：2026 年三季度国内航油出厂价同比 +42%。
  · 多家航司发声反对低水平内卷。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "收入十年没动，成本涨了四成",
        "客公里收益与航油出厂价，两个方向",
        source="来源：第一财经 2026-12-02；航油价格据国泰海通研报。",
        punch="你买到的便宜机票，是航司用利润换来的。",
        foot="事实来源：三大航客公里收益停在十年前；国内航线较 15 年前降超 20%；"
             "三季度航油出厂价同比 +42%。")

    card(ax, 0.045, 0.470, 0.400, 0.200, RED, lw=1.3)
    ax.text(0.070, 0.628, "客公里收益", fontsize=8.4, color=RED, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.570, "十年持平", fontsize=20.0, color=RED, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.510, "较 15 年前降超 20%", fontsize=7.6, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.545, 0.470, 0.400, 0.200, SLATE, lw=1.3)
    ax.text(0.570, 0.628, "航油出厂价", fontsize=8.4, color=SLATE, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.570, "+42%", fontsize=24.0, color=SLATE, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.510, "2026 年三季度同比", fontsize=7.6, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.045, 0.300, 0.900, 0.135, LIGHT, face="white")
    ax.text(0.068, 0.400, "一个被忽略的指标：客公里收益", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.358, "每位旅客每飞一公里，航司能收到多少钱。比「平均票价」更准，因为它剔除了航线长短。",
            fontsize=7.7, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.322, "这个数字在降，意味着你买机票的性价比一直在提高。",
            fontsize=7.7, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_两个方向")


def fig2():
    fig, ax = page(
        "为什么票价涨不上去",
        "不是不想涨，是涨不动",
        source="来源：基于公开报道的产业结构分析。",
        punch="内卷不是竞争太激烈，是竞争的方式太单一。",
        foot="说明：本图为原因的定性分析，不含具体的航线与客座率数据。")

    flow(ax, [
        ("竞争太激烈", "航线重叠\n同线多家在飞", SLATE),
        ("高铁分流", "千公里以内\n高铁更有竞争力", NAVY),
        ("价格敏感", "休闲旅客对价格\n比对时间更敏感", RED),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "成本涨了，票价为什么没跟着涨", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("自己消化", "提高客座率、优化航线、压缩非油成本。"),
        ("以价换量", "宁可单价低，也要把座位填满——空座的边际成本是零。"),
        ("囚徒困境", "一家涨价丢份额，一起涨价怕监管，结果是没人敢先动。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_为什么涨不上去")


def fig3():
    fig, ax = page(
        "便宜背后的代价",
        "省下的机票钱，可能在其他地方还回去",
        source="来源：基于公开信息的行业观察。",
        punch="航空安全有严格监管，不存在「为省钱牺牲安全」的空间。",
        foot="说明：本图为影响面的定性分析，不针对任何具体航司。")

    rows = [
        ("服务缩水", "免费餐食标准、行李额度、退改签宽松度都在收紧。", SLATE),
        ("航线减少", "不赚钱的支线与小机场航线会被砍，小城市通达性下降。", NAVY),
        ("余量变小", "非安全领域（翻新频率、备件库存）的成本压力真实存在。", TEAL),
        ("抗风险弱", "长期低利润，遇到油价暴涨或需求骤降，缓冲很薄。", RED),
    ]
    y = 0.700
    for name, note, color in rows:
        card(ax, 0.045, y - 0.090, 0.900, 0.100, color, lw=1.1)
        ax.text(0.070, y - 0.040, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.215, y - 0.040, note, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.112

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "当一个行业开始公开反对内卷，通常意味着它的利润已经薄到难以维持。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_便宜的代价")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
