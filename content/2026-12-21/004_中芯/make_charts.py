# -*- coding: utf-8 -*-
"""《手机芯片少了8%，中芯国际把空出来的产能转去了哪》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "中芯国际 2026 年三季度",
        source="来源：中芯国际三季度业绩与四季度指引（转引自东方财富财富号 2026-12-19）。",
        punch="手机芯片少了 8%，盘子反而创新高。",
        foot="说明：为券商点评转引口径，以公司公告为准。")

    kpi_row(ax, [
        ("三季度收入", "31.9亿美元", "环比 +6.1%，创新高", NAVY),
        ("8英寸等效出货", "300万片", "季度首破，环比 +5.7%", TEAL),
        ("产能利用率", "97.3%", "环比 +3.6 个点", RED),
        ("三季度毛利率", "29.9%", "环比 +4.6 个点", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "手机掉下来的份额，被谁接走了", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("手机", "三季度收入环比 -8%，占收入 14%"),
        ("消费电子", "环比 -1%，仍是第一大块，占 41%"),
        ("电脑与平板", "环比 +26%，占 18%"),
        ("工业与汽车", "环比 +26%，占 19%；互联可穿戴 +18%"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "收入结构",
        "三季度各应用占比",
        source="来源：中芯国际三季度业绩（转引自东方财富财富号 2026-12-19）。",
        punch="手机只占一成四，消费电子占四成一。",
        foot="说明：单位 %，按应用划分的晶圆收入占比。")

    vbars(ax, [
        ("消费\n电子", 41, SLATE),
        ("工业\n与汽车", 19, RED),
        ("电脑\n与平板", 18, NAVY),
        ("智能\n手机", 14, TEAL),
        ("互联\n可穿戴", 7, GRAY),
    ], x0=0.115, base_y=0.385, max_h=0.275, width=0.110, gap=0.065,
        scale=45.0, label_size=7.8, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "手机只占 14%，但它的增速是 -8%；三块需求在补位", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "电脑与平板 +26%、工业与汽车 +26%、互联与可穿戴 +18%，把产能填满。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_收入结构")


def fig3():
    fig, ax = page(
        "三层账",
        "产能为什么能打满",
        source="来源：公开报道与券商点评整理。",
        punch="需求换了个形状，不是消失了。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("手机芯片", NAVY, "掉了一成",
         "智能手机收入\n环比 -8%，\n消费电子 -1%。\n占收入 14%\n的手机，是这\n一轮的拖累。",
         "在缩", "换机少了，\n砍单多了。"),
        ("接棒需求", RED, "三块齐涨",
         "电脑与平板\n+26%，工业\n与汽车 +26%，\n互联可穿戴\n+18%。都是\n成熟制程。",
         "补位", "车规与工业\n粘性更强。"),
        ("价格", TEAL, "涨了 1.8%",
         "产能利用率\n97.3%。调价\n分批落地叠加\n结构优化，平\n均单价环比\n+1.8%。",
         "底气", "满载才有\n议价权。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
