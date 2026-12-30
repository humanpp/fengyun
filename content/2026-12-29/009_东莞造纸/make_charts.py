# -*- coding: utf-8 -*-
"""《玖龙七个基地一天涨50元，废纸却13家全跌》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "造纸：成品涨、废纸跌",
        source="来源：行业资讯、生意社、隆众资讯（2026-12-28）。",
        punch="纸厂涨 50 元，废纸 13 家全跌。",
        foot="说明：纸价为纸厂通知价，废纸价为样本纸厂收购价。")

    kpi_row(ax, [
        ("玖龙涨价基地", "7 个", "12 月 28 日同步上调 50 元/吨", RED),
        ("废纸纸厂调价", "13 跌 0 涨", "跌幅 10—50 元/吨", NAVY),
        ("废纸基准价", "1,582 元/吨", "日跌 1.37%，同比 -8.77%", SLATE),
        ("瓦楞原纸", "2,758 元/吨", "同比 -7.76%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么成品涨、废纸跌：三件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("废纸多", "全国废纸到货率约 114.1%，打包站积极出货，纸厂压价"),
        ("纸厂停", "临近春节多家纸厂停机检修，废纸需求减少、收购价下调"),
        ("成品挺", "瓦楞纸产量环比 -3.69%、产能利用率 64.21%，纸厂挺价"),
        ("需求弱", "春节订单未现，二级厂原纸库存中高位，按需采购"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "纸价与废纸",
        "废纸与瓦楞原纸价格（元/吨，2026-12-28）",
        source="来源：生意社（2026-12-28）。",
        punch="废纸 1,582，瓦楞纸 2,758。",
        foot="说明：为生意社基准价，实际成交价因区域、规格而异。")

    vbars(ax, [
        ("废纸", 1582, SLATE),
        ("瓦楞原纸", 2758, NAVY),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.220, gap=0.160,
        scale=3000.0, label_size=8.6, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "成品涨、原料跌：纸厂的「价差」在扩大，但需求不接",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "12 月 28 日玖龙七大基地上调 50 元/吨；同日 13 家纸厂下调废纸收购价。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_纸价与废纸")


def fig3():
    fig, ax = page(
        "三层账",
        "造纸这条链：废纸、纸厂、纸箱厂",
        source="来源：行业资讯、隆众资讯（2026-12-28）。",
        punch="纸价的底，在纸箱厂的订单。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("废纸", NAVY, "到货 114%",
         "全国到货率\n约 114.1%；\n13 家纸厂\n全跌、0 涨；\n基准价\n1,582 元/吨、\n日跌 1.37%；\n纸厂停机，\n需求减少。",
         "状态", "越卖越跌"),
        ("纸厂", RED, "发函挺价",
         "玖龙 7 个基地\n上调 50 元/吨；\n瓦楞纸产量\n50.62 万吨、\n环比 -3.69%；\n产能利用率\n64.21%；\n1 月 5 日\n部分基地\n再涨 50 元。",
         "状态", "减产挺价"),
        ("纸箱厂", TEAL, "不接货",
         "二级厂原纸\n库存中高位；\n春节订单\n尚未显现；\n按需采购；\n区域瓦楞价\n2,680—2,850\n元/吨；\n涨价难传导。",
         "状态", "需求不接"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
