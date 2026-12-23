# -*- coding: utf-8 -*-
"""《铁矿跌到 651 元，钢厂盈利率只剩一成》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "高产量、低利润、高库存",
        "三个数字同时成立",
        source="来源：上海钢联 2026；我的钢铁网。",
        punch="矿价在跌，库存没去；钢厂在亏，产量没降。",
        foot="说明：盈利率为 247 家样本钢厂口径，库存为 47 港口径。")

    kpi_row(ax, [
        ("矿价跌幅", "−20.8%", "651 元/湿吨", RED),
        ("钢厂盈利率", "11.26%", "年初 38.1%", NAVY),
        ("铁水日均", "230.32 万吨", "仍在高位", SLATE),
        ("港口库存", "1.73 亿吨", "47 港历史高位", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "跌成这样为什么下不去", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("价格", "11 月 17 日一度探至 647 元，三年跌幅 38.2%。"),
        ("成本", "跌破 85—90 美元，非主流矿山就要实质性减产。"),
        ("库存", "3 月曾创 1.72 亿吨新高，至今未走出累库阶段。"),
        ("僵局", "需求减量未止，供给增量确定。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_三个数字")


def fig2():
    fig, ax = page(
        "成本再分配",
        "矿让 274 元，焦拿走 225 元",
        source="来源：我的钢铁网 2026；上海钢联测算。",
        punch="上游让出来的，被中游吃掉了。",
        foot="说明：单位为元/吨铁水，区间为全年累计口径。")

    vbars(ax, [
        ("铁矿让利\n（元/吨）", 274.0, NAVY),
        ("焦炭涨价\n（元/吨）", -225.0, RED),
        ("净节省\n（元/吨）", 48.0, TEAL),
    ], x0=0.080, base_y=0.385, max_h=0.275, width=0.100, gap=0.070,
        scale=320.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "第二根为负值，用向下条形表示焦炭涨价", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "结果：全年吨铁水主原料成本仅降 48 元；钢材价格也在跌，利润没改善多少。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_成本再分配")


def fig3():
    fig, ax = page(
        "成本曲线分层",
        "澳洲 15—23 美元，国产 90 美元以上",
        source="来源：三个皮匠报告 2026；国家统计局口径。",
        punch="资源禀赋的差距，就是定价权的差距。",
        foot="说明：成本为单吨现金成本区间，不同矿区与品位差异大。")

    columns(ax, [
        ("澳洲", TEAL, "15—23 美元",
         "三巨头\n单吨成本。\n\n90 美元以上\n价格环境下，\n毛利率\n仍超 60%。",
         "含义", "价格再跌\n也能赚。"),
        ("巴西", NAVY, "40—60 美元",
         "淡水河谷。\n\n毛利率\n超 30%。\n\n部分巴西矿\n已在减产。",
         "含义", "边际成本线\n附近。"),
        ("国产", RED, "90 美元以上",
         "完全成本约\n520 元/吨。\n\n上半年原矿\n产量 −7.0%。\n\n河北 30% 以上\n小矿整改延期。",
         "含义", "高价也难赚，\n低价先出局。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_成本曲线分层")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
