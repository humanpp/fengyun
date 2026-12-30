# -*- coding: utf-8 -*-
"""《封测产能利用率90%，日月光三季度营收涨42%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "封测：AI 芯片的最后一道关",
        source="来源：Counterpoint（2026-12-27/28）、行业调研（2026-12）。",
        punch="OSAT +30%，日月光 +42%，产能利用率 90%+。",
        foot="说明：产能利用率为行业调研口径，不同厂、产品线差异较大。")

    kpi_row(ax, [
        ("三季度 OSAT 营收", "147 亿美元", "同比 +30%", NAVY),
        ("日月光三季度营收", "+42%", "先进封装与测试供不应求", RED),
        ("封测产能利用率", "90%+", "力成封装、测试均超 90%", RED),
        ("先进封装产能", "+80%", "2026 年全球预计增长", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么封测突然忙起来：三件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("先进封装", "HBM 与 GPU 靠 CoWoS、2.5D/3D 连在一起，工序多、周期长"),
        ("测试变长", "AI 芯片晶体管多、HBM 堆叠层数高，测试项目和测试时间增加"),
        ("产能集中", "先进封装产能集中在少数厂，订单外溢到二线封测厂"),
        ("涨价", "华泰、超丰、力成、福懋科调涨报价；驱动 IC 封测仍受手机拖累"),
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
        "产能利用率",
        "封测产能利用率（%，2026 年四季度）",
        source="来源：行业调研（2026-12）。",
        punch="头部超 90%，华东约七到八成。",
        foot="说明：为行业调研约数，不同厂、不同产线差异较大。")

    vbars(ax, [
        ("力成\n封装", 90, RED),
        ("力成\n测试", 90, RED),
        ("华东\n部分厂", 75, SLATE),
    ], x0=0.060, base_y=0.385, max_h=0.275, width=0.200, gap=0.140,
        scale=100.0, label_size=7.8, value_size=10.5, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "产能利用率 90% 以上：满产，但仍不能满足需求",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "日月光称产能仍无法完全满足需求；先进封装设备采购延续到 2027 年上半年。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_产能利用率")


def fig3():
    fig, ax = page(
        "三层账",
        "封测这条链：先进封装、成熟封测、设备材料",
        source="来源：Counterpoint、公开报道（2026-12）。",
        punch="先进封装在涨，手机 PC 封测还在冷。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("先进封装", NAVY, "供不应求",
         "CoWoS、2.5D、\n3D 堆叠；\n日月光三季度\n营收 +42%；\n台积电把\nCoWoS 后段\n外包给精材；\n产能 2026 年\n预计 +80%。",
         "状态", "排队涨价"),
        ("成熟封测", RED, "分化",
         "打线封装接\n外溢订单；\n华泰、超丰、\n力成、福懋科\n调涨报价；\n菱生按贵金属\n价格浮动报价；\n驱动 IC 封测\n受手机 PC 拖累。",
         "状态", "结构性涨价"),
        ("设备材料", TEAL, "交期长",
         "高阶测试设备\n交期长达一年；\n福懋科\n111.9 亿元\n扩产、南茂\n235 亿元回台；\n设备投资到\n2027 年才\n形成产能。",
         "状态", "扩产有周期"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
