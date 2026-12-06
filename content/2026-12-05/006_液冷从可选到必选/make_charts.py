# -*- coding: utf-8 -*-
"""《机柜功率破 200 千瓦，风冷吹不动了》配套图表

事实口径（CDCE2026 报道经腾讯新闻 2026-12-03；工商时报 2026-12-03）：
  · 单柜功率破 200kW，浸没式优势凸显；冷板式占八成以上。
  · 台达电：AI 数据中心营收占五成，液冷占约 13%。
  · 从"芯片约束"转向"电力+基建瓶颈"（交银国际）。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "风扇吹不动的那个数",
        "AI 把单柜功率推高了约 20 倍",
        source="来源：CDCE2026 数据中心展区报道，经腾讯新闻 2026-12-03。",
        punch="这不是比喻，是物理。",
        foot="说明：200kW 为行业讨论中的门槛值，不同方案临界点有差异。")

    kpi_row(ax, [
        ("单柜功率门槛", "200kW", "越过就基本到头", RED),
        ("冷板式份额", "八成+", "当前落地最广方案", NAVY),
        ("台达液冷营收占比", "13%", "两三年从 0 起来", TEAL),
    ], x0=0.045, y=0.590, w_each=0.270, h=0.150, gap=0.030)

    card(ax, 0.045, 0.320, 0.900, 0.195, LIGHT, face="white")
    ax.text(0.068, 0.482, "空气的比热容很低，能带走的热量有限", fontsize=8.6,
            color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.464, 0.464], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.424, "功率越大，要吹的风越多、风速越高；风速有上限，气流组织也会乱。",
            fontsize=8.0, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "越过 200kW，液冷从「可选项」变成「必选项」。",
            fontsize=7.9, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_两百千瓦")


def fig2():
    fig, ax = page(
        "液冷不是一种，是两种",
        "冷板赢在兼容，浸没等功率再往上走",
        source="来源：CDCE2026 展区报道，经腾讯新闻 2026-12-03。",
        punch="一个行业的技术路线，往往不是「谁更好」，是「谁先用得起」。",
        foot="说明：份额为展会受访人士口径，非第三方统一统计。")

    columns(ax, [
        ("路线一", NAVY, "冷板式液冷",
         "· 在 CPU、GPU 上贴金属板\n"
         "· 板内走冷却液带走热量\n"
         "· 不改服务器形态、机房兼容\n"
         "· 当前份额超八成",
         "软肋", "功率再往上\n就顶不住了"),
        ("路线二", TEAL, "浸没式液冷",
         "· 整台服务器泡在不导电液体\n"
         "· 热量直接被液体吸收\n"
         "· 散热效率更高\n"
         "· 但机箱、运维、液体都要改",
         "优势", "200kW 之上\n增速更快"),
    ], y=0.350, h=0.400, x0=0.045, gap=0.024, w=0.443)

    save(fig, "图2_两条路线")


def fig3():
    fig, ax = page(
        "瓶颈从芯片换成了电和热",
        "订单还在，只是交不出来",
        source="来源：交银国际、国金证券观点，经腾讯新闻 2026-12-03；台达电 2026-12-03。",
        punch="不是没需求，是配套跟不上。",
        foot="说明：四环节为券商归纳，非官方分类。")

    flow(ax, [
        ("芯片功耗升", "GPU/ASIC\n单柜功率上行", SLATE),
        ("散热到顶", "风冷越过\n200kW 失效", RED),
        ("供电成瓶颈", "电力指标\n审批门槛", NAVY),
        ("交付递延", "订单还在\n出货延后", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "四个环节，四件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("电源", "把电高效送到芯片。"),
        ("电力设备", "解决接入和扩容。"),
        ("液冷 / SOFC", "带走高密度热量；电网等不起时现场供电。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_瓶颈转移")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
