# -*- coding: utf-8 -*-
"""《35万吨电解铝产能全停，铝价一周却跌了4.34%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars, hbars)


def fig1():
    fig, ax = page(
        "四个数",
        "铝：供给出了事故，价格却在跌",
        source="来源：上海金属网、华西证券、Mysteel（2026-12-27/28）。",
        punch="35 万吨停产，抵不过淡季累库。",
        foot="说明：事故停产范围为市场消息口径，待后续跟踪。")

    kpi_row(ax, [
        ("事故涉及产能", "35 万吨", "云南某电解铝企业漏铝", RED),
        ("沪铝一周", "-4.34%", "至 18,200 元/吨", SLATE),
        ("电解铝库存", "40 万吨", "周增 1.5 万吨", NAVY),
        ("下游开工率", "60.9%", "环比 -0.4 个百分点", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么事故没能托住铝价：三件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("盘子里", "全国运行产能四千多万吨，35 万吨占比不到 1%"),
        ("季节上", "12 月下旬是消费淡季，北方施工停、加工厂回款"),
        ("库存上", "电解铝库存周增 1.5 万吨，铝水转铸锭，铝锭变多"),
        ("海外看", "2027 年一季度日本铝升水 125 美元，环比降 130 美元"),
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
        "下游开工",
        "铝下游板块开工率（%）",
        source="来源：Mysteel、国海良时期货（2026-12-28）。",
        punch="铝型材 51.8%，拖住整体。",
        foot="说明：为样本企业开工率口径，仅作结构对比。")

    hbars(ax, [
        ("铝箔", 69.0, TEAL),
        ("铝线缆", 66.4, NAVY),
        ("铝板带", 65.6, SLATE),
        ("下游综合", 60.9, RED),
        ("铝型材", 51.8, GRAY),
    ], x_right=0.860, y_top=0.770, step=0.062, bar_h=0.050,
        scale=100.0, value_fmt="{:.1f}%", label_size=7.6, value_size=8.6)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.417, "淡季叠加年末回款，加工厂先缩开工", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    rows = [
        ("综合", "下游开工 60.9%，环比 -0.4 个百分点"),
        ("型材", "建筑铝型材 51.8%，北方施工淡季"),
        ("线缆", "66.4%，环比 -0.8 个百分点，电网招标支撑减弱"),
    ]
    y = 0.372
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.6, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.120, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.036

    save(fig, "图2_下游开工")


def fig3():
    fig, ax = page(
        "三层账",
        "铝这条链：矿紧、氧化铝松、电解铝稳、加工冷",
        source="来源：Mysteel、机构公开观点（2026-12-27/28）。",
        punch="利润从下游往上游走。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("上游", NAVY, "矿与氧化铝",
         "国产铝土矿偏紧、\n价格小涨；\n氧化铝开工高、\n库存 730.9 万吨、\n价格贴近成本；\n行业亏损但\n减产意愿弱。",
         "状态", "过剩磨底"),
        ("中游", RED, "电解铝",
         "运行产能接近\n满产，增量\n有限；\n35 万吨事故\n停产待跟踪；\n成本随氧化铝\n下移，利润\n价差收窄。",
         "状态", "稳中偏弱"),
        ("下游", TEAL, "加工",
         "铝型材、铝线缆、\n铝板带、铝箔；\n开工 60.9%；\n淡季、回款、\n订单不足；\n加工费承压。",
         "状态", "淡季开工低"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
