# -*- coding: utf-8 -*-
"""《英特尔至强6月底涨价16%到23%，服务器也在抢芯片》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "服务器与芯片：涨价、收入与份额",
        source="来源：有芯电子（2026-12-25）、Omdia（2026-12-25 引）、TrendForce。",
        punch="这一轮缺的不只是 GPU。",
        foot="说明：涨价为供应链口径，收入为季度统计。")

    kpi_row(ax, [
        ("至强 6 系列", "16%—23%", "预计本月底涨价", RED),
        ("三季度全球半导体收入", "5,212 亿美元", "连续第六个季度创新高", NAVY),
        ("AI 服务器出货增速", "-9—10 个百分点", "TrendForce 下修 2027—28 年", SLATE),
        ("前十家半导体份额", "78%", "去年为 60%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "三个信号：涨价、集中、缺配套", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("CPU", "英特尔至强 6 系列预计本月底涨价 16%—23%，按系列、型号分档"),
        ("存储", "Omdia：三季度全球半导体收入 5,212 亿美元，存储收入环比 +25%"),
        ("集中", "三星、英伟达、SK 海力士、美光合计贡献近 60%；前十家份额 78%"),
        ("配套", "模拟交期极高、MLCC 超产能、连接器与晶振紧缺、FPGA 40—52 周"),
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
        "算力协议",
        "全球前沿 AI 实验室算力协议 43.86GW 的芯片份额（%）",
        source="来源：摩根大通（2026-12-26 东方财富引）。",
        punch="定制芯片合计已接近一半。",
        foot="说明：为已公开、计划 2026 年及以后落地项目统计，不代表出货份额。")

    vbars(ax, [
        ("英伟达", 28, NAVY),
        ("博通", 23, SLATE),
        ("AMD", 18, TEAL),
        ("Trainium", 16, RED),
        ("TPU", 14, GRAY),
    ], x0=0.060, base_y=0.385, max_h=0.275, width=0.140, gap=0.055,
        scale=30.0, label_size=7.8, value_size=10.6, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "英伟达 28%、博通 23%、AMD 18%、Trainium 16%、TPU 14%（全球算力协议 43.86GW）",
            fontsize=7.9, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "TrendForce：2027—2028 年 AI 服务器出货增速下修 9—10 个百分点，关键部件短缺是原因之一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_算力协议")


def fig3():
    fig, ax = page(
        "三层账",
        "芯片、整机、算力中心：谁在涨、谁在挤、谁在买",
        source="来源：有芯电子（2026-12-25）、Omdia、TrendForce。",
        punch="芯片拿定价权，整机两头受挤，算力中心买单。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("芯片", NAVY, "16%—23%",
         "至强 6 系列本\n月底涨价 16%\n到 23%；模拟\n与电源管理交期\n极高；安世、\n德州仪器 1 月\n涨价；FPGA\n交期 40—52\n周；存储收入\n环比 +25%。",
         "CPU 涨价", "定价权最强"),
        ("整机", RED, "5,212 亿",
         "三季度全球半导\n体收入 5,212\n亿美元，前十家\n占 78%；\nMLCC 超产能；\n高速连接器、\n晶振、继电器\n紧缺；GPU\n交期回落、\n载板仍紧。",
         "好料仍紧", "整机两头挤"),
        ("算力中心", TEAL, "5.35 亿元",
         "南方电网 AI\n算力服务器招标\n约 5.35 亿元：\n华为 3.658 亿\n元、新华三 1.17\n亿元、中兴 0.52\n亿元；算力协议\n43.86GW；\n增速被下修\n9—10 个百分点。",
         "订单在", "预算被成本压"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
