# -*- coding: utf-8 -*-
"""《480兆瓦时熔盐储热投产：存的是热，给的是工厂的蒸汽》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, flow)


def fig1():
    fig, ax = page(
        "四个数",
        "熔盐储热：一个盐罐子的储能",
        source="来源：同花顺财经（2026-12-19）、动力电池联盟数据（2026-12）。",
        punch="它不往电网送电，往工厂送汽。",
        foot="说明：项目规模以企业及官方发布为准。")

    kpi_row(ax, [
        ("熔盐储热", "480MWh", "河北唐山，12-19 投产", RED),
        ("电加热功率", "120MW", "满功率可跑 4 小时", NAVY),
        ("全国新型储能", "1.8亿kW", "预计年底装机", TEAL),
        ("11月储能电池销量", "84.4GWh", "同比 +86%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么要给煤电厂配它", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("以热定电", "供热机组抽汽就得出力，电网要调峰它压不下去"),
        ("解耦", "低谷电加热熔盐存热，供汽时不再从汽轮机抽汽"),
        ("规模", "480 兆瓦时相当于 4 到 5 个百兆瓦时独立储能电站"),
        ("场景", "造纸、化工、食品、纺织，蒸汽一天都不能断"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.158, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "储热怎么走",
        "从低谷电到工业蒸汽",
        source="来源：公开报道与技术资料整理。",
        punch="发电和供热，被一个盐罐拆开了。",
        foot="说明：为工艺示意，不指向具体项目细节。")

    flow(ax, [
        ("低谷电", "电价便宜时段", NAVY),
        ("电加热", "120 兆瓦", TEAL),
        ("熔盐罐", "480 兆瓦时", RED),
        ("工业蒸汽", "上网降到零也能供", SLATE),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025)

    card(ax, 0.045, 0.290, 0.900, 0.270, LIGHT, face="white")
    ax.text(0.068, 0.532, "盐为什么能存热", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.514, 0.514], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("两种盐", "约六成硝酸钠加四成硝酸钾，常压就是液态"),
        ("温度", "冷盐约 290 度、热盐约 565 度，比热容大"),
        ("储能", "电加热把冷盐变热盐，放热时热盐把水变成蒸汽"),
        ("难点", "200 多度会凝固，管道全程伴热；高温腐蚀要维护"),
    ]
    y = 0.474
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.048

    save(fig, "图2_储热怎么走")


def fig3():
    fig, ax = page(
        "三层账",
        "三种储能，三种活法",
        source="来源：公开报道与行业资料整理。",
        punch="电池快而短，熔盐慢而长。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("电池储能", NAVY, "快而短",
         "全国新型储能\n超 1.8 亿千瓦，\n九成以上是锂\n电。毫秒响应，\n持续 2—4 小\n时，只放电。",
         "主力", "建设快、选\n址自由。"),
        ("熔盐储热", RED, "慢而长",
         "480 兆瓦时，\n120 兆瓦加热\n跑 4 小时。放\n的是热，给工\n厂供汽；选址\n要靠近管网。",
         "特殊场景", "赚峰谷价差\n与替代燃料。"),
        ("煤电厂", TEAL, "解耦调峰",
         "原本以热定电，\n要供热就压不\n下出力。加盐\n罐后，发电与\n供汽分开，能\n深度调峰。",
         "改造", "让出调峰空\n间给新能源。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
