# -*- coding: utf-8 -*-
"""《2027年的硅片产能已经卖完：客户提前打半年货款排队》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, flow)


def fig1():
    fig, ax = page(
        "四个数",
        "硅片：2027 年产能售罄",
        source="来源：财联社（2026-12-21）、台胜科法说会（2026-11-27）。",
        punch="明年产能卖完，在这个行业相当罕见。",
        foot="说明：产能与涨价为厂商公开表述，实际执行因客户而异。")

    kpi_row(ax, [
        ("2027 产能", "已售完", "12 英寸、8 英寸、6 英寸", RED),
        ("订单能见度", "到四季度", "环球晶圆口径", NAVY),
        ("客户预付款", "约半年", "为锁 2027—2028 年货", TEAL),
        ("价格预测", "最高 +40%", "机构对 2027 年硅片的判断", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么连 6 英寸都紧了", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("AI 服务器", "12 英寸硅片消耗是通用服务器的 3.8 倍"),
        ("HBM", "同等容量下，消耗 12 英寸硅片是主流内存的 3 倍"),
        ("外溢", "电源管理、功率、光通信落在 8 英寸和 6 英寸"),
        ("预付", "客户提前打约半年货款，只求把产能留给自己"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.168, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "谁在抢",
        "从 AI 需求到硅片售罄",
        source="来源：财联社（2026-12-21）、台胜科法说会（2026-11-27）、SUMCO 测算。",
        punch="12 英寸最紧，8 英寸涨幅更大，6 英寸也满载。",
        foot="说明：为产业链传导示意，不指向具体价格与数量。")

    flow(ax, [
        ("AI 服务器", "用量是通用 3.8 倍", NAVY),
        ("HBM", "12 英寸耗 3 倍", RED),
        ("12 英寸", "最紧，调涨", TEAL),
        ("8 英寸", "涨幅更大", SLATE),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025)

    card(ax, 0.045, 0.290, 0.900, 0.270, LIGHT, face="white")
    ax.text(0.068, 0.532, "外围的三层压强", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.514, 0.514], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("12 英寸", "AI 与 HBM 直接吃掉产能，订单能见度到 2027 年底"),
        ("8 英寸", "电源管理、功率器件、光通信落在成熟制程"),
        ("6 英寸及以下", "今年已满载，价格此前未充分反映供需"),
        ("客户动作", "提前打约半年货款锁 2027—2028 年货"),
    ]
    y = 0.474
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.184, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.048

    save(fig, "图2_产能卖完")


def fig3():
    fig, ax = page(
        "三层账",
        "谁最缺，谁在等",
        source="来源：公开报道与行业资料整理。",
        punch="售罄不等于暴利，涨价先补折旧的坑。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("12 英寸", NAVY, "最紧",
         "AI 服务器消耗\n是通用服务器\n3.8 倍；HBM\n同等容量消耗\n是主流内存 3\n倍。环球晶圆\n订单看到明\n年底。",
         "最缺", "新厂折旧\n2027 上半\n年见顶。"),
        ("8 英寸", RED, "被 AI 电源带紧",
         "电源管理、功\n率器件、光通\n信芯片落在成\n熟制程。意大\n利工厂火灾加\n剧了紧缺，\n客户催交货。",
         "次紧", "涨幅比 12\n英寸更大。"),
        ("6 英寸及以下", TEAL, "满载未涨",
         "今年产能已经\n满载，但价格\n此前没有充分\n反映供需。台\n胜科称各尺寸\n都在调价。",
         "补涨", "小尺寸也要\n重定价。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三种尺寸")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
