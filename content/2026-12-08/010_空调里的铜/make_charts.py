# -*- coding: utf-8 -*-
"""《铜价涨回十万，一台 1.5 匹空调成本多两三百》配套图表

事实口径：
  · 上海 1# 电解铜 100290 元/吨，周环比 +4.59%；11 月低点 96390。
  · 铜占空调整机成本 20%—30%，铜价每涨 1 万元/吨单台 1.5 匹成本 +200—300 元。
  · 铜铝钢塑料合计约占家电成本 40%；R32 +45%；ABS 反弹 57%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "铜价怎么传到空调账上",
        "从盘面到单台成本，四步",
        source="来源：Mysteel 2026-12；机构测算。",
        punch="铜涨 1 万元/吨，单台 1.5 匹空调多 200—300 元。",
        foot="说明：单台成本按 1.5 匹挂机口径测算，不代表全部产品。")

    flow(ax, [
        ("铜价 10 万", "现货升水\n8750 元", RED),
        ("铜管与换热器", "空调用铜\n主要在这两处", NAVY),
        ("单台成本 +300", "1.5 匹\n铜占 20%—30%", SLATE),
        ("三选一", "自己扛\n涨价或减配", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "四类材料占家电成本四成", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("铜铝钢塑料", "四类核心原材料合计约占家电总成本 40%。"),
        ("库存低位", "电解铜现货库存 5.87 万吨，一周减少 0.83 万吨。"),
        ("冶炼减产", "11 月电解铜产量 108.4 万吨，年内偏低。"),
        ("加工费为负", "铜精矿现货加工费 -199.72 美元/干吨。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.176, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_铜怎么传到空调")


def fig2():
    fig, ax = page(
        "不是铜一个人在涨",
        "三种关键材料的价格变化",
        source="来源：Mysteel 家电原材料周报 2026-12-04。",
        punch="铜、塑料、制冷剂同时往上，没法互相抵消。",
        foot="说明：ABS 与 R32 为年初或年内低点至 11 月的区间变化。")

    columns(ax, [
        ("铜", RED, "10.03 万元/吨",
         "· 周环比 +4.59%\n"
         "· 11 月低点 96390 元\n"
         "· 较 10 月末曾跌 12%\n"
         "· 现货升水 8750 元/吨\n"
         "· 占空调成本 20%—30%",
         "影响", "铜涨 1 万元/吨\n单台 1.5 匹\n多 200—300 元"),
        ("制冷剂 R32", NAVY, "6.4 万元/吨",
         "· 年初约 4.4 万元/吨\n"
         "· 涨幅超过四成\n"
         "· 单台用 0.6—0.8 公斤\n"
         "· 单台成本 40—50 元\n"
         "· 去年约 30 元",
         "影响", "看着不多\n但这是纯涨\n没有回落空间"),
        ("塑料 ABS", TEAL, "1.26 万元/吨",
         "· 3 月初约 8000 元/吨\n"
         "· 11 月部分报价 1.26 万\n"
         "· 自低点反弹约 57%\n"
         "· 用于外壳与内构件\n"
         "· 看油价与装置检修",
         "影响", "跟铜不同步\n也不对冲\n只会叠加"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_三样材料")


def fig3():
    fig, ax = page(
        "出口是量的缓冲垫",
        "10 月家电出口同比增速（%）",
        source="来源：海关总署数据，经 Mysteel 2026-12-07 引述。",
        punch="内销排产降 0.5%，出口涨 63.2%——缓冲的是产能，不是利润。",
        foot="说明：12 月空冰洗排产合计 3150 万台、同比降 0.5%，家用空调降 1.5%。")

    hbars(ax, [
        ("空调", 63.2, RED),
        ("冰箱", 26.4, NAVY),
        ("洗衣机", 10.8, TEAL),
    ], x_right=0.800, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="+{}%", label_size=9.0, value_size=11.0, scale=63.2)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "出口与内销，两条不同的线", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("出口涨", "10 月空调 +63.2%，是去年低基数加上海外补库。"),
        ("累计弱", "1—10 月空调累计只涨 2.6%，全年前低后高。"),
        ("内销降", "12 月家用空调排产 1456 万台，同比降 1.5%。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.146, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_出口增速")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
