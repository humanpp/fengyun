# -*- coding: utf-8 -*-
"""《铅价1.56万一吨，再生铅每吨只赚141元谁在撑》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "铅：矿端紧、冶炼亏、下游冷",
        source="来源：长江有色金属网（2026-12-24）、瑞达期货（2026-12-23）、南华期货（2026-12-19）。",
        punch="成本托着价格，需求托不住。",
        foot="说明：利润为机构测算口径，不同样本存在差异。")

    kpi_row(ax, [
        ("1# 铅价", "15,650—15,750", "元/吨，同比 -8.68%", NAVY),
        ("原生铅冶炼利润", "-488.9 元", "每吨，靠白银副产品对冲", RED),
        ("再生铅利润", "141 元", "每吨，此前为 391 元", SLATE),
        ("铅蓄电池开工率", "65.48%", "连续八周下行", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么 1.56 万的铅价还能站住", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("矿紧", "国产 Pb50 加工费 -300 元/金属吨、进口 -250 美元/干吨，2021 年以来最低"),
        ("废贵", "废电瓶 9,025—9,050 元/吨，跌得比成品慢，再生铅利润被压缩"),
        ("库堆", "再生铅厂库增约六成至 2.8 万吨，原生铅厂库增至 1.16 万吨"),
        ("过剩", "2026 年全球精炼铅过剩 9 万吨，2027 年预计扩大到 16.3 万吨"),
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
        "利润账",
        "再生铅冶炼利润（元/吨）",
        source="来源：瑞达期货（2026-12-23）。",
        punch="成品跌得快，废电瓶跌得慢，中间就薄了。",
        foot="说明：为机构测算的行业利润口径，不代表所有企业。")

    vbars(ax, [
        ("11 月", 391, NAVY),
        ("12 月 23 日", 141, RED),
    ], x0=0.210, base_y=0.385, max_h=0.275, width=0.240, gap=0.190,
        scale=480.0, label_size=9.4, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "原生铅冶炼利润 -488.9 元/吨，白银副产品收益 1,062.5 元/吨对冲",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "铅蓄电池开工率 65.48%、连续八周下行；电动自行车整车减停产拖累配套订单。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_利润账")


def fig3():
    fig, ax = page(
        "三层账",
        "矿端、冶炼、电池，谁在撑着谁",
        source="来源：瑞达期货、南华期货、我的钢铁网（2026-12）。",
        punch="主产品亏钱，副产品赚钱。",
        foot="说明：为产业链分工描述，不指向具体企业。")

    columns(ax, [
        ("矿与原生铅", NAVY, "靠白银",
         "国产 Pb50 加工\n费 -300 元/金属\n吨、进口 -250 美\n元/干吨；原生铅\n冶炼利润\n-488.9 元/吨；\n白银副产品收益\n1,062.5 元/吨\n对冲；开工率\n54.13%。",
         "副产品", "银价一跌，亏\n损就露出来。"),
        ("再生铅", RED, "利润薄",
         "废电瓶 9,025—\n9,050 元/吨，跌\n得比成品慢；再\n生铅利润 391→\n141 元/吨；开工\n率 44.6%；厂库\n增约六成至 2.8\n万吨；大型炼厂\n开始减停产。",
         "边际供给", "一亏就缩量，\n缩量才托底。"),
        ("电池厂", TEAL, "在收缩",
         "五省铅蓄电池开\n工率 65.48%，连\n续八周下行、同\n比 -8.75%；电动\n自行车新规令整\n车减停产；汽车\n替换平稳；年末\n关账盘库，采购\n以刚需为主。",
         "需求冷", "厂库堆在冶炼\n厂里，迟早要\n流到市场。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
