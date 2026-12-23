# -*- coding: utf-8 -*-
"""《一个月装了19.79GWh，储能电芯只卖0.34元一瓦时》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "储能：装机翻倍，电芯低价",
        source="来源：CESA（转引自东吴证券 2026-12-21）、上海有色网（2026-12-18）。",
        punch="装机在抢，产能在抢，价格看谁跑得快。",
        foot="说明：装机与销量为行业统计口径，电芯为机构均价。")

    kpi_row(ax, [
        ("11月新增装机", "19.79GWh", "环比 +102.7%", RED),
        ("1—11月累计", "142.1GWh", "新型储能新增装机", NAVY),
        ("储能电池销量", "84.4GWh", "11 月，同比 +86%", TEAL),
        ("314Ah 电芯", "0.341元/Wh", "SMM 12-18 均价", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么装机旺、电芯还跌", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("抢装", "年底并网节点，项目集中在四季度投运"),
        ("扩产", "314Ah 成标准规格，二线厂集中上产线"),
        ("成本", "碳酸锂 9.1 万元一吨，成本上、售价下"),
        ("出口", "储能出口 23.1GWh，同比 +111.3%"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.122, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "三种规格价格",
        "方形磷酸铁锂储能电芯",
        source="来源：上海有色网（2026-12-18 价格更新）。",
        punch="电芯越大，一瓦时越便宜。",
        foot="说明：单位元/Wh，含税均价，周度更新口径。")

    vbars(ax, [
        ("100Ah\n（元/Wh）", 0.3835, SLATE),
        ("280Ah\n（元/Wh）", 0.372, NAVY),
        ("314Ah\n（元/Wh）", 0.341, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.140, gap=0.105,
        scale=0.45, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "314Ah 均价 0.341 元/Wh，比 100Ah 便宜约一成二", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "直流侧储能电池预制舱 0.448 元/Wh，集成环节只剩约一毛钱空间。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三种规格价格")


def fig3():
    fig, ax = page(
        "三层账",
        "储能这条链谁在赚钱",
        source="来源：公开报道与机构报价整理。",
        punch="电芯体量最大、议价最弱。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("电芯厂", NAVY, "增收不增利",
         "11 月储能电\n池销量 84.4\nGWh，同比\n+86%。314Ah\n均价 0.341\n元/Wh 还在\n跌；碳酸锂\n9.1 万元一吨。",
         "两头挤", "量涨、价跌、\n原料涨。"),
        ("集成与设备", RED, "更稳",
         "直流侧预制舱\n0.448 元/Wh，\n扣掉电芯剩\n约 0.107 元。\n集中式 PCS\n0.096 元/瓦，\n串式 0.115。",
         "赚钱", "系统、电力\n设备更稳。"),
        ("项目与海外", TEAL, "抢装与出海",
         "11 月新增装\n机 19.79GWh，\n环比翻倍。储\n能出口 23.1\nGWh，同比\n+111.3%。墨\n西哥 1.64GWh。",
         "增量", "海外收益条\n件更好。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
