# -*- coding: utf-8 -*-
"""《一瓶酒三个价：卖 218，进价 228，成交 200》配套图表

事实口径（每日经济新闻/同花顺 2026-12-04；新浪财经酒价内参；南方+；上证报）：
  · 王子酒（酱香经典 2026 版）零售价 258 → 218 元（12-01）。
  · 合同价 228 元、终端约 200 元，每瓶倒挂约 28 元。
  · 飞天零售均价 1751 元；李渡高粱 1955 提价 10—20 元/瓶。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "一瓶酒的三个价",
        "茅台王子酒（酱香经典 2026 版）",
        source="来源：每日经济新闻、同花顺 2026-12-04；i茅台 2026-12-01 调价。",
        punch="卖 218，进价 228，成交 200。",
        foot="说明：合同价为经销商口径；终端成交价为媒体报道的市场观察值。")

    kpi_row(ax, [
        ("官方零售价", "218元", "由 258 元下调 40 元", NAVY),
        ("经销商合同价", "228元", "出厂结算口径", SLATE),
        ("终端成交价", "200元", "市场实际成交", RED),
    ], x0=0.045, y=0.590, w_each=0.270, h=0.150, gap=0.030)

    card(ax, 0.045, 0.320, 0.900, 0.195, LIGHT, face="white")
    ax.text(0.068, 0.482, "每卖一瓶，经销商亏约 28 元", fontsize=8.6,
            color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.464, 0.464], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.424, "从酒厂拿货 228 元，在终端卖 200 元——差额靠酒厂补贴或搭售补。",
            fontsize=8.0, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "官方价 218 仍比成交价高约 10%：指导价定在了市场之上。",
            fontsize=7.9, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_三个价")


def fig2():
    fig, ax = page(
        "倒挂是怎么形成的",
        "从出厂到成交，钱在哪一段消失",
        source="来源：每日经济新闻 2026-12-04；经销商访谈。",
        punch="这不是卖酒，是套利。",
        foot="说明：为单瓶价格链条示意，未含税费与返利。")

    flow(ax, [
        ("出厂 228 元", "经销商\n拿货价", SLATE),
        ("批发与仓储", "运费、仓储\n资金占用", NAVY),
        ("终端 200 元", "市场实际\n成交价", RED),
        ("每瓶亏 28 元", "靠补贴或\n搭售补回", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "厂家为什么要主动降这 40 元", fontsize=8.6,
            color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("渠道会停", "亏一两个月能扛，亏一年就少进货、只进好卖的。"),
        ("乱价温床", "官方 258、市场 200，中间 58 元落差就是串货空间。"),
        ("丢失定价权", "消费者学会「等一等就便宜」，厂家再也调不动价。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.166, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_价格链")


def fig3():
    fig, ax = page(
        "三个方向，同一个月",
        "往上收、往下贴、往外扩",
        source="来源：新浪财经酒价内参 2026-12-04；上证报 2026-12-04；南方+ 2026-12-04。",
        punch="有稀缺性的能提价，没有的只能贴近市场。",
        foot="说明：三类产品定位不同，价格方向不可直接比较。")

    columns(ax, [
        ("飞天", NAVY, "往上收",
         "· 零售均价 1751 元\n"
         "· 自营门店多次上调至 1766\n"
         "· 非标产品代售制、同价销售\n"
         "· 核心是压渠道套利",
         "逻辑", "供不应求\n收回定价权"),
        ("系列酒", RED, "往下贴",
         "· 王子酒 258 → 218\n"
         "· 官方价贴近市场价\n"
         "· 给渠道留顺价空间\n"
         "· 核心是修复倒挂",
         "逻辑", "需求不足\n先让渠道活"),
        ("其他品牌", TEAL, "分化",
         "· 李渡 1955 提价 10—20 元\n"
         "· 理由是老酒稀缺\n"
         "· 同日白酒指数 +2.23%\n"
         "· 但洋河微跌 0.08%",
         "逻辑", "复苏不是\n一起复苏"),
    ], y=0.355, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_两套逻辑")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
