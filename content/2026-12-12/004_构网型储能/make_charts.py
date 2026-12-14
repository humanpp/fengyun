# -*- coding: utf-8 -*-
"""《储能不只是充电宝：电网要它扛住 3 倍电流 10 秒》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个关键数",
        "构网型和跟网型差在哪",
        source="来源：中关村储能产业技术联盟与高工产研数据，转引自三个皮匠报告 2026。",
        punch="贵的不是电量，是那 10 秒的支撑。",
        foot="说明：3 倍为短时过载支撑能力，非持续输出。")

    kpi_row(ax, [
        ("过流能力", "3 倍 / 10 秒", "跟网型仅 1.1—1.5 倍", RED),
        ("无功响应", "≤10 ms", "跟网型是百毫秒级", NAVY),
        ("系统成本", "+10—20%", "变流器贵 30—50%", SLATE),
        ("2026 一季度渗透率", "19.2%", "2025 年为 12.8%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "贵的那部分，买的是稳定性", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("先行市场", "构网型单位兆瓦时经济收益比传统储能高 50% 到 150%。"),
        ("改造测算", "构网型改造后净收益增加 73.5%。"),
        ("逻辑", "电量卖给市场，稳定性卖给电网，后者越来越稀缺。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=TEAL, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.046

    save(fig, "图1_四个关键数")


def fig2():
    fig, ax = page(
        "一个跟着走，一个带头走",
        "跟网型与构网型的四个差别",
        source="来源：三个皮匠报告、湖北省发改委 2026-10-22。",
        punch="电网越弱，跟网型越容易失稳。",
        foot="说明：短路比为衡量电网强度的指标，数值越低电网越弱。")

    columns(ax, [
        ("跟网型", SLATE, "电流源",
         "先测到电网电压\n和频率，再跟着\n往里灌功率。\n\n相位靠锁相环\n跟踪，电网一弱\n就找不到参照。",
         "过流能力", "1.1—1.5 倍额定，\n无功只有 1 倍。"),
        ("构网型", RED, "电压源",
         "自己把电压和\n频率立起来。\n\n不依赖外部相位\n参考，短路比\n低到 1.1 也能\n稳定运行。",
         "过流能力", "3 倍额定 / 10 秒，\n主动撑住电压。"),
    ], y=0.215, h=0.500, x0=0.045, gap=0.030, w=0.440)

    save(fig, "图2_跟网与构网")


def fig3():
    fig, ax = page(
        "渗透率的三年",
        "构网型在新型储能中的占比",
        source="来源：CNESA、GGII、国海证券，转引自三个皮匠报告 2026。",
        punch="2026 年大储的 35% 是预测值，不是已实现的数。",
        foot="说明：2026 年大储 35% 为机构预测口径。")

    vbars(ax, [
        ("2025 年", 12.8, GRAY),
        ("2026 一季度", 19.2, NAVY),
        ("2026 大储（预测）", 35.0, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.130, gap=0.105,
        scale=40.0, label_size=8.6, value_size=13.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "但规模还很小", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "2026 年上半年 31 个项目、新增并网近 9GWh，平均每个项目不到 0.3GWh——还在多场景试，单项目不算大。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_渗透率")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
