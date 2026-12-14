# -*- coding: utf-8 -*-
"""《欧线一周涨 8.5%，货代说这钱不是自己赚的》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "同一天，两种走势",
        "欧线在涨，美线在跌",
        source="来源：上海航运交易所 SCFI（2026-12-04）；工商时报、同花顺财经。",
        punch="三条推手，没有一条是需求突然变好。",
        foot="说明：SCFI 为即期订舱报价指数，与结算价 SCFIS 存在差异。")

    kpi_row(ax, [
        ("SCFI 综合", "3,606.44", "周涨 1.03%，两连涨", NAVY),
        ("欧线 40 尺", "+8.49%", "4,063 美元/FEU", RED),
        ("美西 40 尺", "-4.18%", "6,091 美元/FEU", TEAL),
        ("最高 PSS", "1,600 美元", "40 尺柜附加费", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "12 月欧线为什么涨", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("长约谈判", "新年度长约在谈，挺价是为了给长约定基准。"),
        ("节前备货", "农历年前出货高峰，提前收舱位。"),
        ("欧洲塞港", "走运河的船和绕好望角的船集中到港。"),
        ("美线对照", "淡季货量弱，控舱也顶不住，运价在跌。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四大航线分化")


def fig2():
    fig, ax = page(
        "边加船，边挺价",
        "空班少了，运力多了",
        source="来源：物流巴巴、海通期货集运周报（2026-12）。",
        punch="12 月运力比 11 月多，靠 rolling 撑装载率。",
        foot="说明：运力为周均计划口径，空班数为统计值，随船期调整。")

    vbars(ax, [
        ("11 月\n周均运力", 33.22, GRAY),
        ("12 月\n周均运力", 35.63, NAVY),
        ("2027 新船\n（万 TEU）", 69.30, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=80.0, label_size=8.2, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "2027 年欧线新船交付是 2026 年的 1.8 倍", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "11 月统计到 15 艘空班，12 月 8 艘；复航还会额外释放运力。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_近强远弱")


def fig3():
    fig, ax = page(
        "两条水道",
        "一条在收紧，一条在放开",
        source="来源：巴拿马运河管理局 A-44-2026；Lloyd's List、行业复航公告。",
        punch="巴拿马是美东的麻烦，苏伊士是欧线的压力。",
        foot="说明：吃水与通航配额随水情变化，复航节奏以船公司公告为准。")

    columns(ax, [
        ("在收紧", RED, "巴拿马",
         "11 月降雨 75 毫米，\n历史均值 415 毫米。\n\n12 月 27 日起，\n新闸吃水\n50 → 49 英尺。\n\n日配额暂维持 34 艘。",
         "影响", "吃水降一英尺，\n每船少装一批箱。"),
        ("在放开", TEAL, "苏伊士",
         "11 月曼德通行\n1,380 艘次，\n为 2023 年 12 月\n以来最高。\n\nAE2 已首航，\nAE3、AE1 排期。",
         "影响", "复航等于\n把绕行的船\n释放出来。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.440)

    save(fig, "图3_两条水道")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
