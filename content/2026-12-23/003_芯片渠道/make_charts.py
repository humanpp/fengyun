# -*- coding: utf-8 -*-
"""《芯片涨了一年，118家分销商的库存反而多了4%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "四个数",
        "渠道端的 12 月：价格停住，库存回来",
        source="来源：瑞银半导体分销商追踪第 27 期（2026-12-22），覆盖 118 家分销商。",
        punch="涨价传到最后一公里，库存从抢变备。",
        foot="说明：按收入暴露加权，为投行渠道调研口径。")

    kpi_row(ax, [
        ("12 月渠道定价", "+1%", "环比，各品类 -1%—+2%", NAVY),
        ("价格同比", "+14.5%", "17 个月来首次放缓", TEAL),
        ("渠道总库存", "+4%", "上月 +5%", RED),
        ("微处理器库存", "+11%", "存储器 +7%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "这 118 家分销商看的是什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("覆盖面广", "微控制器、电源、模拟、存储、传感器、射频、处理器"),
        ("接近终端", "卖给中小设计公司、代工厂、方案商，报价最贴供需"),
        ("涨势企稳", "2025 下半年至 2026 年的涨价已基本传导至渠道"),
        ("风险提示", "库存积累、终端需求或走弱、价格涨势放缓"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "库存回来了",
        "12 月环比变化（%）",
        source="来源：瑞银半导体分销商追踪第 27 期（2026-12-22）。",
        punch="从抢货到备货，渠道的动作变了。",
        foot="说明：恩智浦为所有产品线库存增幅；其余为报告口径。")

    hbars(ax, [
        ("渠道总库存", 4, NAVY),
        ("存储器", 7, TEAL),
        ("恩智浦库存", 10.5, SLATE),
        ("微处理器", 11, RED),
    ], x_right=0.840, y_top=0.740, step=0.076, bar_h=0.058,
        scale=12.0, value_fmt="+{}%", label_size=8.2, value_size=8.6)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.417, "为什么库存会涨", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    rows = [
        ("补库", "货能拿到了，客户按计划备货，不再恐慌性囤货"),
        ("分化", "电容器在高端、传感器在低端；微控制器环比持平"),
        ("压力", "前几个月高价拿货的渠道，按现价卖，价差在变薄"),
    ]
    y = 0.372
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.6, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.036

    save(fig, "图2_库存变化")


def fig3():
    fig, ax = page(
        "三层账",
        "谁在涨价，谁开始备货",
        source="来源：瑞银半导体分销商追踪第 27 期（2026-12-22）。",
        punch="周期放缓时，最难受的是最后接货的人。",
        foot="说明：为产业链位置描述，不指向具体企业。")

    columns(ax, [
        ("原厂", NAVY, "还在涨",
         "德州仪器同比涨幅\n近三个月持续上升；\n12 月渠道加权价\n格同比 +14.5%，\n仍处两位数；微控\n制器同比 +7%。\n产能仍按计划释放。",
         "分化", "有的还能提价，\n有的已经提不动。"),
        ("分销商", RED, "从抢到备",
         "总库存环比 +4%，\n微处理器 +11%、存\n储器 +7%；恩智浦\n库存 +10%—11%；\n英飞凌、意法半导\n体中个位数增长。",
         "备货", "货不缺了，价差\n薄了。"),
        ("设计与终端", TEAL, "比转嫁",
         "涨价基本传导到渠\n道，通用料按季度\n谈价、按需下单；\n高端、车规、服务\n器用芯片仍偏紧；\n终端需求或走弱。",
         "压力", "接下来拼的是把\n成本变成价值。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
