# -*- coding: utf-8 -*-
"""《一个机柜142千瓦，风冷吹不动了：液冷成了必选项》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "一台机柜的热，风冷带不走",
        source="来源：同花顺（2026-12-24）、机构研报（2026-12-23）、中航证券（转引自和讯）。",
        punch="单柜 142 千瓦，液冷从选配变必选。",
        foot="说明：功率为机柜最高口径；渗透率、市场为机构预测。")

    kpi_row(ax, [
        ("GB300 NVL72 机柜", "142 千瓦", "最高功率", RED),
        ("液冷渗透率", "15%→35%", "2026 年底预测", NAVY),
        ("全球液冷容量", "14.2→36.9", "吉瓦，2026→2027", TEAL),
        ("液冷市场规模", "154→319", "亿美元，2026→2027", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么风冷不行了", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("功率高", "单柜从 10 千瓦走到 30—120 千瓦，最高 142 千瓦"),
        ("介质到头", "空气能带的热量有限，风扇再大也有上限"),
        ("PUE 1.3", "八大算力枢纽数据中心平均 PUE 约 1.3"),
        ("电费大", "部分机房散热系统最高吃掉整座数据中心 40% 的电"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "两年翻倍",
        "全球液冷容量（吉瓦）",
        source="来源：中航证券（转引自和讯，2026-12-24）。",
        punch="14.2 到 36.9，只隔一年。",
        foot="说明：为机构预测口径，对应市场规模约 154 亿→319 亿美元。")

    vbars(ax, [
        ("2026 年", 14.2, TEAL),
        ("2027 年", 36.9, NAVY),
    ], x0=0.220, base_y=0.385, max_h=0.275, width=0.240, gap=0.190,
        scale=42.0, label_size=9.0, value_size=12.0, unit=" GW")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "冷板式占 2025 年国内液冷市场 93.5%",
            fontsize=8.4, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "GB300 到 Vera Rubin：冷板转向微通道大模组，分配装置向兆瓦级扩容，快接头弹性最大。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_两年翻倍")


def fig3():
    fig, ax = page(
        "三层账",
        "谁在赚这场散热的钱",
        source="来源：澎湃新闻（2026-12-24）、同花顺（2026-12-24）。",
        punch="越靠近芯片和接口，越有议价权。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("芯片与服务器", NAVY, "热源",
         "GB300 NVL72 机柜\n最高 142 千瓦；\n英伟达 Rubin、谷\n歌第八代 TPU 全面\n液冷；华为\nAtlas950 SuperPoD\n全液冷；单柜\n30—120 千瓦。",
         "源头", "算力堆得越高，\n散热越贵。"),
        ("液冷部件", RED, "放量",
         "渗透率约 15% →\n35% 以上；冷板、\n分配装置、快接\n头、管路、液冷机\n柜；冷板式占国内\n液冷市场 93.5%；\n国内多家厂商已切\n入头部供应链。",
         "刚需", "按机柜走的部\n件先受益。"),
        ("资本与并购", TEAL, "下注",
         "维谛未交付订单\n150 亿美元；伊顿\n95 亿美元买 Boyd，\n艺康 47.5 亿美元\n买 CoolIT，三星拟\n145 亿美元买\nModexus；并购总\n额接近 2,000 亿元。",
         "热钱", "散热成了算力\n的前置条件。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
