# -*- coding: utf-8 -*-
"""《钠电订单100吉瓦时，硬碳负极卖3.5万还亏钱》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "钠电：订单在飞，出货很慢",
        source="来源：GGII、证券时报、行业研究资料（2026-12）。",
        punch="订单 100GWh，出货 5—6GWh。",
        foot="说明：订单为公开披露口径，含合作意向；出货为行业估算。")

    kpi_row(ax, [
        ("年内钠电订单", "100GWh+", "截至 2026 年 10 月，同比 +15 倍", RED),
        ("实际出货", "5—6GWh", "多数企业交付数百 MWh", NAVY),
        ("硬碳负极价格", "3—4.5 万元/吨", "主流成交区间", SLATE),
        ("下游目标价", "≤2 万元/吨", "钠电平价的关键", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么订单多、出货少：三件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("价格", "钠电芯 0.4—0.5 元/Wh，比磷酸铁锂高 30%—40%"),
        ("材料", "硬碳负极 3—4.5 万元/吨，下游只接受 2 万元以内"),
        ("产能", "硬碳厂扩产在前、订单在后，亏损仍在抛售库存"),
        ("场景", "储能、启停、两轮车、港口 AGV 先落地，乘用车靠后"),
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
        "硬碳价格",
        "硬碳负极：现在价格与下游目标（万元/吨）",
        source="来源：行业研究资料（2026-11/12）。",
        punch="现在 3.5 万，目标 2 万：差 1.5 万。",
        foot="说明：现价取 3 万—4.5 万元区间中值 3.5 万元；目标为下游预期。")

    vbars(ax, [
        ("现在价格\n（中值）", 3.5, RED),
        ("下游目标\n（上限）", 2.0, NAVY),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.220, gap=0.160,
        scale=4.0, label_size=8.2, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "硬碳降不下来，钠电的成本曲线就压不下去",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "储能型硬碳要求容量 320mAh/g 以上；前驱体得率低、批次一致性难，成本下降慢。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_硬碳价格")


def fig3():
    fig, ax = page(
        "三层账",
        "钠电这条链：硬碳、正极、电芯",
        source="来源：GGII、行业研究资料（2026-12）。",
        punch="订单可以签得很快，成本只能一吨一吨磨。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("硬碳", NAVY, "3—4.5 万元",
         "储能型要求\n320mAh/g\n以上；\n主流成交\n3—4.5 万元\n/吨；\n下游目标\n2 万元以内；\n多数企业\n亏损。",
         "处境", "最贵的一环"),
        ("正极", RED, "产能不足",
         "层状氧化物、\n聚阴离子、\n普鲁士蓝\n三条路线；\n头部正极厂\n产能覆盖不了\n订单，\n核心客户月\n投料数百吨；\n代工成本高。",
         "处境", "也在扩产"),
        ("电芯", TEAL, "0.4—0.5 元/Wh",
         "比磷酸铁锂\n高 30%—40%；\n宁德时代\n储能系统\n批量下线；\n海博思创\n3 年 60GWh\n协议；\n场景先储能、\n启停、两轮车。",
         "处境", "等成本平价"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
