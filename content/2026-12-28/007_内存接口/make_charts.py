# -*- coding: utf-8 -*-
"""《内存现货跌了17.7%，这颗接口芯片的订单却多三成》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "内存接口芯片：2026 年前三季度与四季度订单",
        source="来源：澜起科技三季报、广发证券研报（2026-12-26）。",
        punch="现货在跌，订单在涨。",
        foot="说明：在手订单为预计四季度交付口径，不等于已确认收入。")

    kpi_row(ax, [
        ("前三季营收", "54.14 亿", "同比 +33.4%", NAVY),
        ("前三季归母净利", "32.37 亿", "同比 +98.3%", RED),
        ("三季度互连收入", "20.47 亿", "同比 +49.3%，毛利率 68.4%", SLATE),
        ("四季度在手订单", "25—27.9 亿", "为三季度互连收入的 1.22—1.36 倍", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "内存接口芯片：服务器内存条上的「信号修补员」", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("是什么", "RCD（寄存时钟驱动器）：接住 CPU 的地址、命令、时钟，再重新驱动"),
        ("用在哪", "服务器内存条「1 颗 RCD + 10 颗数据缓冲芯片」，速率越高越需要"),
        ("为什么涨", "DDR5 子代升级（第三、四、五子代出货占比提升），单条内存价值量上行"),
        ("为什么紧", "标准参与、客户认证、长期交付壁垒高，全球能做的厂商不多"),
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
        "现货跌幅",
        "内存现货价格近期跌幅（%）",
        source="来源：公开市场跟踪数据（2026-12-24/27）。",
        punch="现货先跌，合约还没动。",
        foot="说明：为不同时间窗口、不同品种的跌幅，仅作方向对照，不可直接相加。")

    vbars(ax, [
        ("DDR5 芯片\n近四周", 17.7, RED),
        ("DDR4 芯片\n近四周", 15.8, NAVY),
        ("NAND 512Gb\n近一月", 34.2, TEAL),
    ], x0=0.140, base_y=0.385, max_h=0.275, width=0.200, gap=0.150,
        scale=40.0, label_size=7.6, value_size=10.5, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "现货是温度计，合约是体温：现货先动，合约后动",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "最后一条 DDR5 8GB SO-DIMM 合约价 165 美元，仍是 10 月 30 日的数字。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_现货跌幅")


def fig3():
    fig, ax = page(
        "三层账",
        "内存这条链：颗粒、接口芯片、模组",
        source="来源：澜起科技三季报、公开市场数据（2026-12）。",
        punch="颗粒赚周期的钱，接口芯片赚代际的钱。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("上游", NAVY, "晶圆与封测",
         "内存颗粒由\n少数原厂生产；\n接口芯片为\n无晶圆厂模式，\n晶圆制造与\n封测外包；\n产能、工艺、\n良率都受\n外部约束。",
         "特点", "重资产、强周期"),
        ("中游", RED, "接口芯片",
         "RCD、数据\n缓冲芯片；\nDDR5 子代\n逐代升级；\n标准参与、\n客户认证、\n长期交付；\n毛利率 68.4%。",
         "壁垒", "规格与认证"),
        ("下游", TEAL, "模组与服务器",
         "内存模组厂、\n服务器厂；\nAI 推理带动\nCPU 与内存\n需求；\n内存形态在\n变（LPDDR、\n定制模组）。",
         "变量", "形态与用量"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
