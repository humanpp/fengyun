# -*- coding: utf-8 -*-
"""《每卖十台装载机六台电动，挖掘机只有半个点》配套图表

事实口径：
  · 1—10 月电动装载机 41545 台 +72.3%，渗透率 32.2%，国内 64.13%。
  · 电动挖掘机 1—10 月 1238 台，渗透率 0.53%。
  · 10 月挖机 20225 台 +11.8%（国内 9501、出口 10724）。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "64% 与 0.5%",
        "国内电动化渗透率对比（%）",
        source="来源：中国工程机械工业协会，经同花顺 2026-12-04 引述。",
        punch="相差一百二十倍——这不是技术早晚，是划不划算。",
        foot="说明：装载机为国内渗透率，挖掘机为 1—10 月整体渗透率。")

    hbars(ax, [
        ("装载机（国内）", 64.13, RED),
        ("挖掘机（整体）", 0.53, NAVY),
    ], x_right=0.800, y_top=0.700, step=0.110, bar_h=0.070,
        value_fmt="{:.2f}%", label_size=9.2, value_size=11.5, scale=64.13)

    kpi_row(ax, [
        ("电动装载机", "41545 台", "同比 +72.3%", RED),
        ("电动挖掘机", "1238 台", "渗透率 0.53%", NAVY),
        ("装载机 10 月", "11820 台", "出口 5948 台", TEAL),
        ("挖机 10 月", "20225 台", "同比 +11.8%", SLATE),
    ], x0=0.050, y=0.230, w_each=0.216, h=0.150, gap=0.024)

    save(fig, "图1_两个渗透率")


def fig2():
    fig, ax = page(
        "三个条件，装载机全占了",
        "为什么装载机能电动",
        source="来源：行业分析，经同花顺 2026-12-04 引述。",
        punch="场地固定、回本一年多、有电可充——账自己会算。",
        foot="说明：回本周期按典型工况与电价测算，地区差异较大。")

    columns(ax, [
        ("条件一", RED, "工况固定",
         "· 在料场里转圈\n"
         "· 作业半径很短\n"
         "· 负载相对稳定\n"
         "· 举升与刹车可回收\n"
         "· 电池不用做大",
         "结果", "电池小\n成本低\n寿命长"),
        ("条件二", NAVY, "回本清晰",
         "· 燃油版约二十多万\n"
         "· 电动版三十多万\n"
         "· 差价十万左右\n"
         "· 电费是油费的三到五成\n"
         "· 一年多省回来",
         "结果", "老板自己\n就能算清\n不用讲环保"),
        ("条件三", TEAL, "有电可充",
         "· 料场与搅拌站有电\n"
         "· 装一个充电桩即可\n"
         "· 夜间充电白天干活\n"
         "· 不用建沿路网络\n"
         "· 不用换电站",
         "结果", "基础设施\n不用等\n自然发生"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_为什么装载机能电动")


def fig3():
    fig, ax = page(
        "挖掘机为什么慢",
        "三个条件全不成立",
        source="来源：行业公开资料汇总，2026-12。",
        punch="最要命的一条是：挖掘机跟着工程走，没有固定电源。",
        foot="说明：为一般性场景分析，不针对特定品牌与吨位。")

    flow(ax, [
        ("工况太杂", "矿山重载\n市政轻载", RED),
        ("重载耗电", "电流极大\n发热与衰减", NAVY),
        ("地点流动", "跟着工程走\n没处充电", SLATE),
        ("只能用在", "隧道、夜间\n固定料场", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "技术上也多一道坎", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("装载机的改法", "发动机换电机，传动结构不用大改，供应链成熟。"),
        ("挖掘机的难处", "核心是液压系统，电动液压效率提升有限。"),
        ("另一条路", "电动直驱要去掉液压，结构重做、可靠性重验。"),
        ("最怕的事", "机器停在工地，一天损失可能上万，客户不敢试新方案。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_三个条件")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
