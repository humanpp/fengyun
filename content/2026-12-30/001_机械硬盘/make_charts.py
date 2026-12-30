# -*- coding: utf-8 -*-
"""《AI抢走硬盘：8TB从1170涨到2850，交期52周》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "机械硬盘 2026：AI 把产能吃光了",
        source="来源：什么值得买、日经新闻、TrendForce、同花顺（2026-12）。",
        punch="8TB 两年涨 1.5 倍，交期要等一年。",
        foot="说明：价格为渠道或机构口径，随型号和时间波动。")

    kpi_row(ax, [
        ("8TB 酷狼（2024.10→2026.9）", "1170→2850 元", "两年涨约 1.5 倍", RED),
        ("近线盘交期", "52 周", "TrendForce 口径", NAVY),
        ("希捷最新季度毛利率", "57.3%", "2023 财年为 18.3%", TEAL),
        ("数据中心占希捷出货容量", "约 90%", "近线盘被云厂锁到 2028 年", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么涨：三件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("需求", "AI 训练要留原始数据、日志、版本，冷数据只能放机械盘"),
        ("供给", "三家占约八成产能，不扩产，只把单盘容量做大"),
        ("长约", "云厂商把 2027 年产能提前锁走，零售只能排队"),
        ("价格", "3.5 英寸 1TB 合约价 74.5 美元，连续第 7 个季度上涨"),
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
        "毛利率三年",
        "希捷毛利率：从辛苦生意到高毛利（%）",
        source="来源：Baird 报告、同花顺（2026-12-24）。",
        punch="18.3% → 45.6% → 57.3%。",
        foot="说明：按美国通用会计准则；财年与季度口径不同，仅看趋势。")

    vbars(ax, [
        ("2023 财年", 18.3, SLATE),
        ("2026 财年", 45.6, TEAL),
        ("最新季度", 57.3, RED),
    ], x0=0.060, base_y=0.385, max_h=0.275, width=0.200, gap=0.140,
        scale=70.0, label_size=7.8, value_size=10.5, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "西部数据：每 TB 售价同比涨 28%，管理层预计还要涨",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "出货台数几乎没增，增长来自每块盘多装盘片、磁头和容量。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_毛利率")


def fig3():
    fig, ax = page(
        "三层账",
        "机械硬盘这条链：三巨头、云厂、零售",
        source="来源：公开报道（2026-12）。",
        punch="涨价的钱留在最上游，等货的是零售。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("三巨头", NAVY, "锁价到 2028 年",
         "希捷、西数、\n东芝约占八成\n产能；不扩产，\n按容量扩产；\n2027 年产能\n基本售罄；\n长约签到\n2028 年、\n部分到 2031 年。",
         "卡点", "产能垄断"),
        ("云厂商", RED, "先锁货",
         "AI 数据中心的\n冷数据、日志、\n训练集；\n数据中心占\n希捷出货容量\n约九成；\n云厂拿走全球\n约六成出货；\n接受涨价、\n拉长合约。",
         "卡点", "长约锁量"),
        ("零售", TEAL, "排队",
         "NAS、装机、\n监控盘被排在\n大容量近线盘\n之后；\n8TB 从 1170\n涨到 2850；\n闲置旧盘\n也跟着涨价；\n二手盘水也深。",
         "结果", "等货等价"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
