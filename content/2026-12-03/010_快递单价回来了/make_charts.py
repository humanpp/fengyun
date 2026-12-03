# -*- coding: utf-8 -*-
"""《快递量涨 3.8%，收入涨 6.6%：单价终于回来了》配套图表

事实口径（国家邮政局，经上游新闻 2026-12-01 报道；中国邮政集团 2026-11-24）：
  · 前 10 月收入 12981.5 亿元 +6.6%；业务量 1688.2 亿件 +3.8%。
  · 东中西收入占比 73.6%/15.6%/10.8%；业务量占比 68.8%/20.8%/10.4%。
  · 11-11 处理 7.01 亿件（日常 151%，+9.7%）；10-21 至 11-10 日均超 5.5 亿件，峰值 7.29 亿件。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "收入跑赢了件量",
        "前 10 个月的两个增速",
        source="来源：国家邮政局，经上游新闻 2026-12-01 报道。",
        punch="收入涨得比件量快，只可能意味着一件事：单票收入在回升。",
        foot="事实来源：收入 12981.5 亿元（+6.6%）；业务量 1688.2 亿件（+3.8%）。")

    card(ax, 0.045, 0.470, 0.400, 0.200, NAVY, lw=1.3)
    ax.text(0.070, 0.628, "业务收入", fontsize=8.4, color=NAVY, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.570, "+6.6%", fontsize=26.0, color=NAVY, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.508, "12981.5 亿元", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.545, 0.470, 0.400, 0.200, SLATE, lw=1.3)
    ax.text(0.570, 0.628, "业务量", fontsize=8.4, color=SLATE, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.570, "+3.8%", fontsize=26.0, color=SLATE, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.508, "1688.2 亿件", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.045, 0.300, 0.900, 0.135, LIGHT, face="white")
    ax.text(0.068, 0.400, "倒推一下单票收入", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.358, "今年约 7.69 元/件，去年同期约 7.49 元——涨了约 0.2 元，涨幅约 2.7%。",
            fontsize=7.7, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.320, "0.2 元不多，但过去几年这个数字一直在往下走。",
            fontsize=7.7, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_两个增速")


def fig2():
    fig, ax = page(
        "为什么单价能涨",
        "一条人为纠偏，一条被动应对，一条主动升级",
        source="来源：基于公开信息的行业分析。单票收入为估算值，非官方口径。",
        punch="只靠第一条，政策一松，价格可能又回去。",
        foot="说明：本图为原因的定性分析，不含具体价格调整数据。")

    flow(ax, [
        ("反内卷", "治理低于成本价揽收\n低价单减少", NAVY),
        ("成本推动", "人力、运输、场地\n持续上涨", SLATE),
        ("结构升级", "次日达、当日达\n占比提升", TEAL),
    ], y=0.590, x0=0.045, w=0.260, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "区域结构：一个容易被忽略的细节", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.412, "东部收入占 73.6%、业务量占 68.8%；中西部正好相反（收入 26.4%、业务量 31.2%）。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "说明东部单票收入更高，中西部更低。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "中西部业务量占比已超三成，网络正在向县域和乡镇下沉。",
            fontsize=7.6, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图2_为什么单价能涨")


def fig3():
    fig, ax = page(
        "量还在涨，方式变了",
        "双十一的几个数字",
        source="来源：国家邮政局监测；中国邮政集团 2026-11-24 发布。",
        punch="不增加人，靠流程和数据提升吞吐。",
        foot="说明：无人配送车为苏州一地样本，不代表全国推广进度。")

    rows = [
        ("单日峰值", "7.29 亿件，刷新纪录（10-21 至 11-10 期间）", RED),
        ("双十一当天", "7.01 亿件，达日常业务量 151%，同比 +9.7%", NAVY),
        ("平均速度", "全国每秒 4000 多个包裹被揽收", TEAL),
        ("末端自动化", "苏州无人车 560 台、线路超 200 条，效率提升 3—6 倍", SLATE),
    ]
    y = 0.700
    for name, note, color in rows:
        card(ax, 0.045, y - 0.084, 0.900, 0.094, color, lw=1.1)
        ax.text(0.070, y - 0.040, name, fontsize=8.2, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.230, y - 0.040, note, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.116

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "从「用亏损换规模」到「价值驱动」——这个转向能不能稳住，看政策、成本、服务三件事。",
            fontsize=7.4, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_对普通人的影响")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
