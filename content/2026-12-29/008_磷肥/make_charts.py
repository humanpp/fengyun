# -*- coding: utf-8 -*-
"""《磷肥出口少了97.8%：一铵二铵还在跌，谁在买》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "磷肥：出口归零，价格走弱",
        source="来源：海关数据、生意社、行业资讯（2026-12-28）。",
        punch="二铵出口 -97.8%，一铵出口 -93.7%。",
        foot="说明：出口为 2026 年 1—11 月累计同比；价格为行业主流报价。")

    kpi_row(ax, [
        ("二铵出口", "-97.8%", "1—11 月出口 7 万吨", RED),
        ("一铵出口", "-93.7%", "1—11 月出口 11 万吨", RED),
        ("一铵价格", "3,500—3,600", "55% 粉，元/吨", NAVY),
        ("复合肥开工", "34.11%", "冬储预收慢、到货约 1 成", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么磷肥弱：四条线一起压", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("出口", "二铵 -97.8%、一铵 -93.7%，国际通道几乎关闭"),
        ("内需", "复合肥开工 34.11%，冬储预收 4—7 成、到货 1 成"),
        ("成本", "硫磺 3,819 元/吨三连平、硫酸 987 元/吨走弱、磷矿 950 元/吨"),
        ("供给", "一铵开工 44.58%、二铵 32.63%，大厂扛价、小厂停"),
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
        "出口降幅",
        "2026 年 1—11 月磷肥出口同比降幅（%）",
        source="来源：海关数据、行业资讯（2026-12-28）。",
        punch="二铵 -97.8%，一铵 -93.7%。",
        foot="说明：为 1—11 月累计出口量同比降幅，仅作绝对降幅对比。")

    vbars(ax, [
        ("磷酸二铵", 97.8, RED),
        ("磷酸一铵", 93.7, NAVY),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.220, gap=0.160,
        scale=110.0, label_size=8.6, value_size=11.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "出口只剩零头：二铵 7 万吨、一铵 11 万吨",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "出口通道收窄，国内供给多出来；复合肥开工只有 34.11%，磷肥只能降价。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_出口降幅")


def fig3():
    fig, ax = page(
        "三层账",
        "磷肥这条链：硫磺磷矿、磷铵、复合肥",
        source="来源：生意社、行业资讯（2026-12-28）。",
        punch="挂牌稳、成交弱；大厂扛、小厂停。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("原料", NAVY, "成本下移",
         "硫磺基准价\n3,819 元/吨，\n三连平；\n硫酸 987\n元/吨走弱；\n磷矿石 950\n元/吨；\n硫磺港存\n106.96 万吨。",
         "状态", "成本支撑弱"),
        ("磷铵", RED, "挂牌稳成交弱",
         "一铵 55% 粉\n3,500—3,600\n元/吨；\n二铵 64%\n4,300—4,350\n元/吨；\n一铵开工\n44.58%；\n二铵开工\n32.63%。",
         "状态", "低开工保价"),
        ("复合肥", TEAL, "不备货",
         "开工 34.11%；\n冬储预收\n4—7 成、\n到货约 1 成；\n经销商打款\n锁单、暂缓\n提货；\n复合肥价格\n同比跌近 5%。",
         "状态", "需求不接"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
