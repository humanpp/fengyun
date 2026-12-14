# -*- coding: utf-8 -*-
"""《全球变压器厂只开动 64%，缺的不是订单是绕线工》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars, hbars)


def fig1():
    fig, ax = page(
        "四个关键数",
        "订单排到六年后，产能却空着三分之一",
        source="来源：伯恩斯坦 EP Shanghai 2026 调研，转引自腾讯新闻 2026-12-09。",
        punch="缺的不是厂房，是能把线包绕对的人。",
        foot="说明：产能利用率按全球产量与装机产能测算。")

    kpi_row(ax, [
        ("产能利用率", "64%", "三分之一产能空转", RED),
        ("熟练工是首瓶颈", "56%", "受访企业占比", NAVY),
        ("北美交期", "4—5 年", "部分排到 2031 年", SLATE),
        ("中国产能占比", "约 60%", "产量占一半以上", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "到 2030 年，最大的瓶颈是什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("熟练劳动力", "56% 的受访企业把它列在第一位。"),
        ("工程能力", "46%；材料与零部件 40%；制造产能 37%。"),
        ("信心错位", "多数预计产能会大幅提升，仅 30% 认为劳动力会改善。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.046

    save(fig, "图1_四个关键数")


def fig2():
    fig, ax = page(
        "交期的刻度",
        "同一个产品，差距以年计",
        source="来源：伯恩斯坦调研、中国战略新兴产业网 2026-11-07。",
        punch="交期不是一个速度问题，是短板长度问题。",
        foot="说明：中国中小厂 15—20 天对应标准化配电产品，与大型高压不可直接比较。")

    vbars(ax, [
        ("美国大型变压器", 128, NAVY),
        ("发电机升压变压器", 144, SLATE),
        ("变压器套管", 200, RED),
    ], x0=0.130, base_y=0.385, max_h=0.275, width=0.130, gap=0.100,
        scale=200.0, label_size=8.4, value_size=12.0, unit=" 周")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "最慢的零件，比整机还慢", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "套管历史交期 14—16 周，如今约 200 周。整机的交付能力，由最慢的那个零件决定。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_交期的刻度")


def fig3():
    fig, ax = page(
        "三道瓶颈",
        "人都缺、件都缺、门还进不去",
        source="来源：伯恩斯坦调研 2026；中国机械工业联合会与中电联口径。",
        punch="产能建起来也接不到单——名录是闭环。",
        foot="说明：87 家指具备 35—550 千伏全电压等级资质的数量。")

    columns(ax, [
        ("第一道", NAVY, "缺人",
         "绕线是手上活：\n看图纸、排线、\n垫绝缘、防短路。\n\n一台一个设计，\n中型厂一年\n只做几十台。",
         "周期", "新产线 3—5 年，\n好工人也要以年计。"),
        ("第二道", RED, "缺件",
         "套管交期约\n200 周。\n\n大型冲击电压\n发生器采购\n以年计。\n\n材料这头反而松：\n铜涨、硅钢在跌。",
         "结果", "有厂房有工人，\n没有件也出不了货。"),
        ("第三道", TEAL, "缺名录",
         "进任何市场都要\n型式试验报告\n和运行业绩。\n\n没业绩进不了名录，\n进不了名录\n拿不到订单。",
         "结构", "3,000 家企业里，\n只有 87 家有全\n电压等级资质。"),
    ], y=0.190, h=0.500, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三道瓶颈")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
