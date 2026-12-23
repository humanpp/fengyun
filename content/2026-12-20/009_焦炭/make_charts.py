# -*- coding: utf-8 -*-
"""《焦炭涨了50块，焦企每吨还亏124元：炉子停了就报废》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "焦炭：涨了价，还在亏",
        source="来源：央广网（2026-12-18）、兰格钢铁网（2026-12-16）、上海钢联（2026-12-18）。",
        punch="涨 50 块，离扭亏还差一截。",
        foot="说明：吨焦亏损为机构理论测算口径，不同焦企差异较大。")

    kpi_row(ax, [
        ("首轮提涨", "+50—55元", "湿熄焦/干熄焦，每吨", RED),
        ("吨焦亏损", "124元", "兰格 12-16 测算", NAVY),
        ("独立焦企开工", "70.52%", "较 6 月 75% 以上回落", TEAL),
        ("钢厂盈利率", "9.52%", "超九成钢厂亏损", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "一轮涨价背后，是三个低", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("低利润", "焦企亏 200 元以上，涨 50 只是减亏"),
        ("低库存", "焦企厂内库存约 61 万吨，近五年低位"),
        ("低开工", "独立焦企产能利用率 70.52%，靠降负荷减亏"),
        ("弱需求", "钢厂盈利率 9.52%，铁水降到 224.49 万吨"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.152, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "吨焦的账",
        "入炉煤成本与焦炭均价",
        source="来源：兰格钢铁网（2026-12-16，转引自央广网）。",
        punch="成本 2238，售价 2115，中间是 124 元的亏空。",
        foot="说明：单位元/吨，全国独立焦企口径。")

    vbars(ax, [
        ("入炉煤成本\n（元/吨）", 2238, SLATE),
        ("焦炭均价\n（元/吨）", 2115, RED),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.160, gap=0.170,
        scale=2400.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "焦炭涨了 50 元，焦煤同期也涨，吨焦仍亏 124 元", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "炼焦煤现货指数 12 月初 1904.4，12 月 17 日 1939.8；竞拍流拍率降到 0.6%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_吨焦的账")


def fig3():
    fig, ax = page(
        "三层账",
        "这条链上谁最难受",
        source="来源：公开报道与行业资料整理。",
        punch="涨价只是让最弱的环节少流点血。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("上游焦煤", NAVY, "年底反而紧",
         "冬储备煤、\n\n寒潮阻运、\n\n年末安检，\n\n竞拍流拍率\n\n从 50% 掉到\n\n0.6%。\n",
         "在涨", "焦煤涨的，\n吃掉涨幅。"),
        ("中游焦企", RED, "亏着还得开",
         "吨焦亏 124\n\n到 400 元。\n\n炉子停了就\n\n等同报废，\n\n只能降负荷\n\n硬撑。\n",
         "最难受", "停不起，\n也赚不到。"),
        ("下游钢厂", TEAL, "九成在亏",
         "盈利率仅\n\n9.52%，铁\n\n水降到 224\n\n万吨。冬储\n\n只有约 7 家\n\n钢厂出政策。\n",
         "在缩", "能接受涨\n已是咬牙。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
