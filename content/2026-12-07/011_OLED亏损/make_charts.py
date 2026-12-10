# -*- coding: utf-8 -*-
"""《亏了 24 亿还在建线，OLED 的钱去哪了》配套图表

事实口径：
  · 维信诺 2026 前三季营收 59.56 亿元（-1.58%）、归母净利 -24.31 亿元（亏损扩大 49.76%）。
  · 单季 -9.12 亿元；2025 年全年 -23.89 亿元；国内 AMOLED 出货 Q3 同比 -20%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "越亏越建，越建越亏",
        "维信诺：收入、亏损与行业出货",
        source="来源：公司三季报；行业统计 2026-12。",
        punch="收入只跌 1.58%，亏损扩大近一半。",
        foot="说明：亏损为归母净利润口径。")

    kpi_row(ax, [
        ("前三季营收", "59.56", "亿元，同比 -1.58%", NAVY),
        ("前三季净利", "-24.31", "亿元，亏损扩大 49.76%", RED),
        ("三季度单季", "-9.12", "亿元", RED),
        ("行业出货", "-20%", "AMOLED，三季度同比", GRAY),
    ], x0=0.050, y=0.560, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.235, 0.900, 0.240, LIGHT, face="white")
    ax.text(0.068, 0.442, "为什么收入小跌、利润大跌", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.424, 0.424], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("量", "国内 AMOLED 出货三季度同比 -20%，环比 -10%。"),
        ("价", "产品价格继续下探，规模增长没变成利润。"),
        ("折旧", "产线一开，折旧照提，不随产量下降。"),
        ("2025 全年", "净利 -23.89 亿元，今年前三季已超过。"),
        ("需求", "手机 OLED 出货预计同比 -7%，折叠 +23% 但基数小。"),
    ]
    y = 0.390
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.036

    save(fig, "图1_亏损与产线")


def fig2():
    fig, ax = page(
        "三头一起挤",
        "OLED 亏损的结构原因",
        source="来源：Counterpoint；企业公告与公开报道。",
        punch="不是经营不善，是结构问题。",
        foot="说明：三条原因为公开信息归纳，未做权重拆分。")

    flow(ax, [
        ("需求退", "手机 OLED\n预计 -7%", RED),
        ("供给增", "三条 8.6 代线\n2026—2027 释放", SLATE),
        ("价格跌", "量价双降\n竞争残酷", NAVY),
        ("折旧压", "两三百亿投资\n每年摊几十亿", GRAY),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "8.6 代线是什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("世代", "指的是玻璃基板尺寸，越高切得越多。"),
        ("6 代", "切手机屏最经济。"),
        ("8.6 代", "切平板、笔记本、显示器最经济。"),
        ("窗口", "中尺寸 OLED 是增长最快的市场，谁先跑通良率谁拿单。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_为什么越扩越亏")


def fig3():
    fig, ax = page(
        "三条线，抢一个窗口",
        "8.6 代 OLED 的三种进度",
        source="来源：企业公开信息；Omdia；公开报道 2026-12。",
        punch="晚一年，窗口就关了。",
        foot="说明：投产时间为企业规划，可能调整。")

    columns(ax, [
        ("三星 A6", NAVY, "已量产",
         "· 8.6 代线\n"
         "· 2026 年量产\n"
         "· 良率突破 90%\n"
         "· 苹果 MacBook Pro 独家\n"
         "· 首年供货约 250 万块",
         "位置", "领先一步\n吃到第一波\n中尺寸订单"),
        ("TCL 华星 t8", RED, "在装机",
         "· 广州 8.6 代印刷 OLED\n"
         "· 总投资约 295 亿元\n"
         "· 月产能 2.25 万片\n"
         "· 10/31 核心设备搬入\n"
         "· 2027Q4 量产",
         "位置", "印刷路线\n材料利用率高\n良率还在爬"),
        ("维信诺合肥", TEAL, "待投产",
         "· 8.6 代线\n"
         "· 计划 2027 年投产\n"
         "· 前三季亏 24.31 亿\n"
         "· 控制权存在变数\n"
         "· 整合压力最大",
         "位置", "钱最紧\n时间最晚\n最需要整合"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三条产线")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
