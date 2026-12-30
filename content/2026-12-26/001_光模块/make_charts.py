# -*- coding: utf-8 -*-
"""《光模块订单排到2027年，龙头却要19.54亿预付款抢料》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "光模块龙头：订单、客户与预付款",
        source="来源：每日经济新闻（2026-12-25）、21 世纪经济报道（2026-12-25）。",
        punch="订单是客户给的，交付要自己抢料。",
        foot="说明：前五大客户与销量为 2025 年及 2026 年上半年口径。")

    kpi_row(ax, [
        ("9 月底预付款", "19.54 亿元", "年初约 7,400 万元，主要预付材料款", RED),
        ("前五大客户", "75.98%", "2025 年采购额 290.56 亿元", NAVY),
        ("最大客户", "24.06%", "2025 年采购额 92.01 亿元", SLATE),
        ("上半年光模块销量", "1,899 万只", "2026 年上半年", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么订单排到 2027 年还要抢料", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("订单", "绝大部分客户已完成 2027 年订单下达，未见砍单，仅年度调价"),
        ("缺料", "实际交付能力低于客户需求，个别客户下调指引只是缩小缺口"),
        ("垫钱", "9 月底其他非流动资产 19.54 亿元，主要预付长期材料款"),
        ("集中", "2025 年前五大客户占营收 75.98%，客户主导关键物料分配"),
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
        "预付款变化",
        "其他非流动资产：年初 vs 9 月底（亿元）",
        source="来源：每日经济新闻（2026-12-25）、21 世纪经济报道（2026-12-25）。",
        punch="19.54 亿元，约为年初的 26 倍。",
        foot="说明：其他非流动资产主要为预付长期材料采购款。")

    vbars(ax, [
        ("年初（7,400 万元）", 0.74, SLATE),
        ("9 月底（19.54 亿元）", 19.54, RED),
    ], x0=0.220, base_y=0.385, max_h=0.275, width=0.220, gap=0.180,
        scale=19.54, label_size=8.6, value_size=11.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "预付长期材料采购款：19.54 亿元，约为年初 7,400 万元的 26 倍",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "2027 年锁定的 DSP 规模接近订单需求；客户对关键物料分配有较强主导权。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_预付款变化")


def fig3():
    fig, ax = page(
        "三层账",
        "客户、公司、同行：订单背后的钱与料",
        source="来源：21 世纪经济报道、每日经济新闻（2026-12-25）。",
        punch="客户有主导权，公司先付钱，同行都在扩产。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("客户", NAVY, "75.98%",
         "前五大客户占\n营收 75.98%；\n最大客户 92.01\n亿元、占 24.06%；\n2027 年订单已\n下达，未见砍单；\n关键物料分配\n由大客户主导。",
         "谁定分配", "客户有主导权"),
        ("公司", RED, "19.54 亿",
         "9 月底其他非流\n动资产 19.54 亿\n元，年初 7,400\n万元；主要是预\n付长期材料款；\n2027 年锁定\nDSP（数字信号\n处理器）接近订单需求。",
         "先付钱", "拿料靠预付"),
        ("同行", TEAL, "2028 年",
         "新易盛成都、泰\n国扩产，交付\n800G、1.6T；\n光迅科技定增\n20.74 亿元，项\n目 2028 年可\n用；华工科技\n批量交付。",
         "都在扩产", "产能还没到"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
