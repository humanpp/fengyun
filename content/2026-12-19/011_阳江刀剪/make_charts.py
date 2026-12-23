# -*- coding: utf-8 -*-
"""《全国 75% 的刀是阳江造的，出厂 400 贴上洋牌子卖 4000》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "阳江刀剪的四个数",
        "一个地级市的份额",
        source="来源：广州日报（2026-10-22）、南方日报（2026-12）。",
        punch="做得好已经做到了，卖得贵还在路上。",
        foot="说明：份额与规模为行业协会及媒体口径，价差为行业举例。")

    kpi_row(ax, [
        ("产量占全国", "75%", "出口量占全国 85%", RED),
        ("产业规模", "550亿元", "全产业链，出口 160 多国", NAVY),
        ("前 8 月出口", "29.5亿元", "同比 +3.7%，对俄 +53.1%", TEAL),
        ("价差", "10倍", "出厂 400 元，品牌卖 4000 元", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么一把刀可以差十倍", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("品牌", "标是别人的，溢价就是别人的"),
        ("渠道", "国际品牌进商场与推荐位，代工只能进白牌位"),
        ("标准", "别人定标准，你按标准做，做得再好也是按要求做"),
        ("材料", "粉末钢、高端不锈钢过去靠进口，现在开始自研"),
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
        "同一把刀，两个价",
        "差的是标和店",
        source="来源：广州日报（2026-10-22）。",
        punch="十倍差价，不在车间里。",
        foot="说明：行业举例价，单位元；不同产品、不同品牌差异很大。")

    vbars(ax, [
        ("代工出口价\n（元）", 400, SLATE),
        ("国际品牌零售\n（元）", 4000, RED),
    ], x0=0.230, base_y=0.385, max_h=0.275, width=0.180, gap=0.230,
        scale=4400.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "阳江刀剪产量占全国 75%，出口量占全国 85%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "两根条为行业举例价，柱高按 4400 归一；比值约 10 倍。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_两个价")


def fig3():
    fig, ax = page(
        "四个角色",
        "谁在往品牌走",
        source="来源：公开报道与行业资料整理。",
        punch="从卖一把刀，到卖一个牌子。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("代工厂", NAVY, "赚加工费",
         "一把刀几十道\n\n工序。\n\n出厂价 400 元，\n\n利润薄。\n\n订单不缺，\n\n缺的是定价权。",
         "位置", "做得最好，\n卖得最便宜。"),
        ("配套厂", RED, "卡在细处",
         "CNC 精度\n\n正负两个丝。\n\nPVD 镀、DLC 涂层、\n\n蚀刻、刀柄材料。\n\n服务 1,000 多家\n\n刀剪企业。",
         "价值", "没有他们，\n做不出高端。"),
        ("品牌路", TEAL, "慢但必须走",
         "收购老字号\n\n王麻子。\n\n十八子起草\n\n国家标准。\n\n跨境电商试点，\n\n厂二代去培训。",
         "进度", "路对了，\n但很慢。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_四个角色")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
