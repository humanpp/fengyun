# -*- coding: utf-8 -*-
"""《签了 298GWh 的储能订单，九成还只是意向》配套图表

事实口径：
  · 2026 上半年海外签约 298GWh，同比 +83%；全球前三季出货 779.9GWh。
  · 前 17 家 16 家中国，合计超 92%；TOP4 占 50.78%；框架协议占比近九成。
  · 阿特斯在手 208.94 亿元；远东 1—11 月 47.87 亿元；海博思创德州 2GWh。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "订单很响，落地很慢",
        "储能出海的四个关键数",
        source="来源：CNESA；SNE Research；行业梳理 2026-12。",
        punch="数百 GWh 订单里，框架协议占了近九成。",
        foot="说明：签约规模为上半年口径，出货为前三季度口径，两者不可直接相加。")

    kpi_row(ax, [
        ("上半年海外签约", "298 GWh", "同比 +83%", RED),
        ("前三季全球出货", "779.9 GWh", "同比 +73%", NAVY),
        ("中国企业市占", "超 92%", "前 17 家中 16 家", TEAL),
        ("框架协议占比", "近九成", "行业梳理口径", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "四个市场，四套逻辑", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("欧洲", "能源安全加户用阳台储能，德波英是核心市场。"),
        ("北美", "老旧电网强制配储，加上 AI 数据中心的备用刚需。"),
        ("中东与澳洲", "光储一体化公用电站，吉瓦级项目持续招标。"),
        ("东南亚与非洲", "离网与工商业削峰填谷，量不大但稳。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.192, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图1_订单有多火")


def fig2():
    fig, ax = page(
        "合同是分等级的",
        "从意向到收入，要过三关",
        source="来源：行业公开资料汇总，2026-12。",
        punch="框架锁量不锁价，中标不等于签约，签约才谈得上收入。",
        foot="说明：行业口径的「在手订单」通常把前两级都算进去。")

    columns(ax, [
        ("第一级", GRAY, "框架协议",
         "· 约定未来几年供多少 GWh\n"
         "· 不定项目、不定价格\n"
         "· 不定交付时间\n"
         "· 可拿去银行做授信\n"
         "· 执行时看情况",
         "性质", "互相占位\n不是互相承诺\n缩水空间最大"),
        ("第二级", NAVY, "中标通知",
         "· 有具体项目与规模\n"
         "· 有价格与工期\n"
         "· 尚未签正式合同\n"
         "· 可能因融资取消\n"
         "· 也可能因审批延期",
         "性质", "比框架实\n但仍可能\n半路生变"),
        ("第三级", RED, "正式供货合同",
         "· 明确交货期\n"
         "· 明确付款条件\n"
         "· 有违约责任\n"
         "· 才能算确定收入\n"
         "· 占比最小的那一层",
         "性质", "这一层\n才是真正\n的订单"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_合同三级")


def fig3():
    fig, ax = page(
        "确定性的量有多少",
        "三家企业披露的订单口径（亿元）",
        source="来源：公司公告与公开信息，2026-12。",
        punch="头部的确定性订单是真的，但规模远小于 298GWh。",
        foot="说明：三者口径不同（在手订单、累计合同、单月中标），不可直接相加。")

    hbars(ax, [
        ("阿特斯 在手订单", 208.94, RED),
        ("远东 1—11 月累计", 47.87, NAVY),
        ("远东 11 月单月", 3.71, TEAL),
    ], x_right=0.800, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{:.2f}", label_size=8.8, value_size=10.5, scale=208.94)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "真实但有限的确定性", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("阿特斯", "在手订单约 208.94 亿元，2027 年出货目标 12—14GWh。"),
        ("海博思创", "德州 2GWh 订单，12 月中标山西 1.48GWh 项目。"),
        ("远东股份", "千万元以上合同口径，把零散小单剔掉了。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.156, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_在手订单")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
