# -*- coding: utf-8 -*-
"""《30家电池厂挤进机房：一块备电电池要扛住10倍放电》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "AIDC 机房备电：厂商、产品与参数",
        source="来源：中国储能网（2026-12-28）。",
        punch="30 家企业，30 多款产品，挤进同一间机房。",
        foot="说明：为公开报道统计口径，产品参数为厂商披露值。")

    kpi_row(ax, [
        ("进入厂商", "30 家", "电池、电源与集成商", NAVY),
        ("在售/发布产品", "30 多款", "打着 AIDC 标签", SLATE),
        ("UPS 备电倍率", "10 倍率", "单柜 600—760 千瓦", RED),
        ("单柜功率", "760 千瓦", "中创新航 120Ah 系统", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "机房为什么突然要电池：三个时间尺度", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("毫秒级", "GPU 负载从三成冲到满载，电压不能掉，电池瞬间顶上"),
        ("秒级", "电网调节按秒计，机房要自己把功率波动压住"),
        ("小时级", "市电中断后撑到柴发启动，或参与更长时的调峰"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.148, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "四家单柜功率",
        "AIDC 备电单柜功率（千瓦）",
        source="来源：中国储能网（2026-12-28）。",
        punch="单柜 600—760 千瓦，功率还在往上走。",
        foot="说明：为厂商公开产品参数，测试口径不完全一致，仅作量级对比。")

    vbars(ax, [
        ("中创新航\n120Ah", 760, RED),
        ("亿纬\n备电柜", 660, TEAL),
        ("双登\n备电柜", 630, NAVY),
        ("南都\n备电柜", 600, SLATE),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.160, gap=0.070,
        scale=800.0, label_size=7.6, value_size=10.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "三个指标较劲：倍率（能带多大负荷）、功率密度（占多大面积）、寿命（几年换一次）",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "同样标 10 倍率的产品，报价能差三成；参数越来越像，价格越来越难守。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_单柜功率")


def fig3():
    fig, ax = page(
        "三层账",
        "机房备电：电芯、系统、机房",
        source="来源：中国储能网（2026-12-28）。",
        punch="门开了，账还没算清。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("上游", NAVY, "电芯",
         "高倍率电芯：\n120Ah、85Ah 等\n专用规格；\n钠电、半固态\n也在进场；\n倍率、低温、\n循环寿命是\n核心指标。",
         "卡点", "倍率与寿命"),
        ("中游", RED, "系统",
         "备电柜、电池包、\n热管理、控制；\n单柜 600—760\n千瓦；\n价格战从最挤\n的 UPS 备电\n灰区开打。",
         "结果", "产品同质化"),
        ("下游", TEAL, "机房",
         "数据中心业主与\n总包；看重交付\n记录、认证与\n故障响应；\n订单集中在\n少数几家。",
         "门槛", "交付与认证"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
