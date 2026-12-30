# -*- coding: utf-8 -*-
"""《戴尔握着950亿美元AI服务器订单，卡住的是内存》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "AI 服务器：订单、客户、现金与产能",
        source="来源：工商时报（2026-12-27）、外媒（2026-12-25）。",
        punch="订单不缺，缺的是内存。",
        foot="说明：客户数为戴尔 AI 数据中心客户口径；超微为月产能。")

    kpi_row(ax, [
        ("戴尔 AI 机柜订单", "950 亿美元", "积压订单口径", RED),
        ("AI 数据中心客户", "6,500 家", "前 8 季 3,200 + 近 3 季 3,300", NAVY),
        ("戴尔账上现金", "116 亿美元", "2027 财年第一季度末", SLATE),
        ("超微月产能", "8,000 机柜", "月产能力已超过", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "950 亿美元订单背后的四个事实", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("机柜", "一台 AI 机柜重 3,000 磅，耗电量相当于 100 多户一般美国家庭"),
        ("瓶颈", "戴尔：订单要交货，卡在内存芯片；观察明年「情况会更糟」"),
        ("模式", "即时生产 + 客户预付款：先有订单再买料，用客户的钱周转"),
        ("同行", "超微 2027 财年营收指引 720—820 亿美元；毛利率约 12%、单客户 44%"),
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
        "6500 家客户",
        "戴尔 AI 数据中心客户：分阶段与合计（家）",
        source="来源：工商时报（2026-12-27）。",
        punch="近 3 个季度新增 3,300 家，超过前 8 个季度总和。",
        foot="说明：均为戴尔披露的 AI 数据中心客户数口径。")

    vbars(ax, [
        ("前 8 个季度", 3200, NAVY),
        ("近 3 个季度", 3300, RED),
        ("合计", 6500, TEAL),
    ], x0=0.150, base_y=0.385, max_h=0.275, width=0.210, gap=0.130,
        scale=6500.0, label_size=8.2, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "8 个季度累积 3,200 家，最近 3 个季度又新增 3,300 家，合计约 6,500 家",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "客户从超大云厂商向中小企业、区域数据中心扩散；订单越分散，交期越难排。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_6500家客户")


def fig3():
    fig, ax = page(
        "三层账",
        "订单、内存、整机：谁在卡、谁在赚",
        source="来源：工商时报（2026-12-27）、外媒（2026-12-25）、高盛（2026-12-27）。",
        punch="利润不在整机，在谁都不能少的内存里。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("订单", NAVY, "950 亿美元",
         "戴尔 AI 服务器\n机柜积压订单\n950 亿美元；\n客户 6,500 家；\n一台机柜 3,000\n磅、耗电≈100\n多户美国家庭；\n采用即时生产\n与客户预付款。",
         "950 亿", "订单不缺"),
        ("瓶颈", RED, "内存",
         "戴尔：要全数\n交货，瓶颈是\n取得足够内存\n芯片；观察明年\n「情况会更糟」；\n高盛：2026 年\n存储价格涨约\n300%；2027 年\n普通内存合约\n价预计再涨\n3%—8%。",
         "卡在内存", "明年更糟"),
        ("整机", TEAL, "12%",
         "超微 2027 财年\n营收指引 720—\n820 亿美元；\n月产能超 8,000\n机柜；毛利率\n约 12%；单一\n客户占营收\n44%；上季自由\n现金流 -4.81\n亿美元。",
         "毛利 12%", "规模大利润薄"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
