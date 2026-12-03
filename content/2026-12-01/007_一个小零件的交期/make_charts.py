# -*- coding: utf-8 -*-
"""
《一个小零件的交期，变成了 40 周》配套图表

事实口径（科创板日报、华尔街见闻 2026-12-01）：
  · 三星电机首次拒绝苹果 MLCC 降价要求，称除非提价否则分配专用产能无经济效益。
  · MLCC 交货周期延长至 40 周；部分消费级产品价格预计上涨 25%—30%。
  · 供应商转向利润更高的 AI 订单，苹果靠规模压价的优势减弱。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "40 周，差不多 9 个月",
        "今天下单，明年秋天才能拿到货",
        source="来源：科创板日报、华尔街见闻 2026-12-01。为特定品类现状，不同规格差异显著。",
        punch="一个几厘钱的零件，能让最强势的采购方被拒绝。",
        foot="事实来源：MLCC 交期延长至 40 周；部分消费级产品价格预计上涨 25%—30%。")

    kpi_row(ax, [
        ("交货周期", "40 周", "约 9 个月", RED),
        ("价格预期", "+25–30%", "部分消费级产品", NAVY),
        ("象征意义", "首次拒绝", "三星电机对苹果降价要求", TEAL),
    ], x0=0.045, y=0.575, w_each=0.283, h=0.145, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.190, LIGHT, face="white")
    ax.text(0.068, 0.462, "MLCC 是什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.442, 0.442], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("作用", "储电、滤波、稳压——凡带电子的设备几乎都要用。"),
        ("用量", "手机几百到上千颗；AI 服务器几千到上万颗。"),
        ("单价", "很多型号只有几厘钱，但缺了什么都做不出来。"),
    ]
    y = 0.405
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_交期四十周")


def fig2():
    fig, ax = page(
        "为什么突然缺了",
        "不是造不出来，是产能被抢走了",
        source="来源：基于公开报道的机制梳理。",
        punch="做 AI 订单的毛利，远高于消费电子。",
        foot="说明：本图为供需机制的定性分析，不含具体产能与毛利数据。")

    flow(ax, [
        ("AI 服务器抢产能", "单机用量是普通服务器\n数倍", RED),
        ("扩产慢", "重资产、要爬良率\n不能「复制一份」", SLATE),
        ("供应商挑客户", "优先给利润高的\n消费电子排队", NAVY),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "对普通人的四层影响", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("整机价格", "单价低但用量大，成本会有可感知变化。"),
        ("上市节奏", "交期 40 周，厂商必须提前大半年备货。"),
        ("维修配件", "维修市场用同样元件，供应紧张会传导到维修价。"),
        ("滞后性", "元件涨价到整机涨价，通常要一到两个季度。"),
    ]
    y = 0.432
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_为什么突然缺了")


def fig3():
    fig, ax = page(
        "议价权在移动",
        "过去是「我给你大订单，你给我最低价」",
        source="来源：基于公开报道的分析。",
        punch="供应链的权力，跟着「谁更需要谁」在移动。",
        foot="说明：本图为议价机制的对比，不针对任何具体企业。")

    columns(ax, [
        ("过去", GRAY, "买方市场",
         "· 产能过剩，供应商抢订单\n"
         "· 大客户用规模换低价\n"
         "· 供应商愿意牺牲毛利\n"
         "· 采购方掌握定价权",
         "前提", "供给大于需求。"),
        ("现在", RED, "卖方市场",
         "· AI 订单把产能吃满\n"
         "· 供应商可以挑客户\n"
         "· 专用产能「经济上不划算」就拒绝\n"
         "· 议价权部分转移",
         "前提", "供给被高毛利需求占满。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图3_议价权的转移")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
