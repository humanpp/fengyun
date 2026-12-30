# -*- coding: utf-8 -*-
"""《银浆一度占电池片成本三成，光伏厂开始不用银了》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "银价过山车，光伏减银不停",
        source="来源：东吴期货（2026-12）、同花顺（2026-12-24）、财联社（2026-12-25）。",
        punch="银价跌了近七成，减银却停不下来。",
        foot="说明：银价为伦敦现货与国内现货不同口径。")

    kpi_row(ax, [
        ("2026 年 1 月高点", "121 美元", "2025 年均价约 40 美元/盎司", RED),
        ("2026 年 12 月", "约 43 美元", "较年内高点回撤近 70%", NAVY),
        ("银浆占电池片成本", "一度超 30%", "超过硅料成第一大项", SLATE),
        ("2026 光伏用银", "预计再降 19%", "2025 年已下降 6%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "银从哪来、到哪去", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("涨", "2025 年均价 40 美元，2026 年 1 月冲上 121 美元/盎司"),
        ("跌", "12 月回到 43 美元附近；国内白银 10,010 元/公斤、同比 -42.43%"),
        ("压", "银占组件成本从不足 12% 升到约 20%，银浆一度占电池片成本 30%"),
        ("减", "TOPCon 单耗 9.12→7.78、HJT 6.79→2.77 毫克/瓦，去银化成工艺"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.112, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "单耗账",
        "两种电池的银耗变化（毫克/瓦）",
        source="来源：东吴期货（2026-12）、中国光伏行业协会。",
        punch="HJT 的银耗，一年降了近六成。",
        foot="说明：为行业平均测算口径，不同厂商、不同产品有差异。")

    vbars(ax, [
        ("TOPCon 2025", 9.12, SLATE),
        ("TOPCon 2026", 7.78, NAVY),
        ("HJT 2025", 6.79, SLATE),
        ("HJT 2026", 2.77, RED),
    ], x0=0.090, base_y=0.385, max_h=0.275, width=0.150, gap=0.080,
        scale=10.0, label_size=8.2, value_size=11.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "三条路：0BB 节银 15%—40%；银包铜银含量降到 10%—50%；电镀铜完全不用银",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "电镀铜金属化成本 <0.05 元/瓦，TOPCon 银浆 0.13—0.18 元/瓦；但产线投资是传统产线的 2—5 倍。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_单耗账")


def fig3():
    fig, ax = page(
        "三层账",
        "银价下跌，谁赚、谁亏、谁在改工艺",
        source="来源：同花顺（2026-12-24）、东吴期货（2026-12）。",
        punch="光伏在退银，汽车和 AI 在吃银。",
        foot="说明：为产业链分工描述，不指向具体企业。")

    columns(ax, [
        ("银矿与回收", NAVY, "利润厚",
         "2026 年上半年原生\n银矿综合成本\n16.27 美元/盎司\n（+47%），但高银\n价把矿企利润率\n推到 62.19 美元\n/盎司；约七成\n银矿是伴生矿，\n不会单独扩产。",
         "成本刚性", "银价高，矿企最\n赚钱；但供给\n扩不出来。"),
        ("银浆厂", RED, "被挤压",
         "银浆按“银价＋\n加工费”定价，\n银价越涨，垫的\n钱越多；下游电\n池片在降价，成\n本转嫁不出去；\n聚和年内跌\n37.79%、帝科跌\n40.95%、市盈率\n转负。",
         "两头挤", "卖得越多，\n垫资越重。"),
        ("电池与组件", TEAL, "去银化",
         "银浆一度占电池\n片成本超 30%；\nTOPCon 单耗\n9.12→7.78、HJT\n6.79→2.77 毫克\n/瓦；银包铜、\n电镀铜、0BB 同\n步推进；用银总\n量台阶式下降。",
         "换工艺", "银价跌了，\n工艺也不回头。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
