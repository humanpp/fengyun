# -*- coding: utf-8 -*-
"""《磷酸锰铁锂扩产60万吨，装机却只有0.3吉瓦时》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "磷酸锰铁锂：扩产与装机的反差",
        source="来源：中国粉体网、行业研究资料（2026-12）。",
        punch="60 万吨扩产，0.3 吉瓦时装机。",
        foot="说明：扩产为名义产能，装机为前三季度国内三元—LMFP 口径。")

    kpi_row(ax, [
        ("名义扩产产能", "60 万吨+", "2026 年公开披露项目", RED),
        ("前三季度装机", "约 0.3GWh", "同比下降 83%", NAVY),
        ("能量密度提升", "15%—20%", "较磷酸铁锂约 150→180Wh/kg", SLATE),
        ("纯用方案节点", "2026 年四季度", "容百科技预计小批量", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么扩产快、装机慢：三件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("需求", "配套车型数量减少，前三季度装机 0.3GWh、同比 -83%"),
        ("技术", "导电性差、锰溶出、循环寿命，需要重新验证"),
        ("账本", "多 15%—20% 能量密度，车企要算消费者愿不愿买单"),
        ("扩产", "德方 11 万吨、裕能 32 万吨、珩创 13 万吨等陆续落地"),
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
        "能量密度",
        "正极材料能量密度（Wh/kg，约数）",
        source="来源：行业研究资料（2026-12）。",
        punch="磷酸锰铁锂比磷酸铁锂高 15%—20%。",
        foot="说明：为行业约数，不同材料体系、电芯设计存在差异。")

    vbars(ax, [
        ("磷酸铁锂", 150, SLATE),
        ("磷酸锰铁锂", 180, RED),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.220, gap=0.160,
        scale=200.0, label_size=8.6, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "能量密度是卖点，但导电性、锰溶出、循环寿命是代价",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "复合方案已落地（腾势 Z9GT、途观 L ePro），纯用方案仍在验证。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_能量密度")


def fig3():
    fig, ax = page(
        "三层账",
        "磷酸锰铁锂这条链：材料、电池、车企",
        source="来源：中国粉体网、行业研究资料（2026-12）。",
        punch="材料厂卖「未来」，车企买「现在」。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("材料", NAVY, "扩产 60 万吨",
         "德方 11 万吨\n已建成；\n裕能 32 万吨\n募投项目；\n珩创 13 万吨；\n白银时代瑞象\n10 万吨；\n名义产能\n超过 60 万吨。",
         "处境", "产能等订单"),
        ("电池", RED, "复合为主",
         "腾势 Z9GT\nLMFP 复合\n+ 硅碳负极；\n途观 L ePro\nLMFP 与\n三元混合；\n容百纯用方案\n预计 2026Q4\n小批量。",
         "处境", "纯用待验证"),
        ("车企", TEAL, "算账",
         "能量密度\n+15%—20%；\n续航多几十\n公里；\n但验证要\n以年计；\n价格战里先\n看消费者愿\n不愿付钱。",
         "处境", "节奏不确定"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
