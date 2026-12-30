# -*- coding: utf-8 -*-
"""《92.6%的钢厂不赚钱，螺纹钢一周才产170万吨》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "钢厂、螺纹钢与库存：一周数据",
        source="来源：我的钢铁网（2026-12-25）。",
        punch="100 家钢厂，93 家不赚钱。",
        foot="说明：为周度样本统计口径，不代表全部企业。")

    kpi_row(ax, [
        ("247 家钢厂盈利率", "7.36%", "环比 -2.16 个百分点", RED),
        ("螺纹钢周产量", "170.26 万吨", "环比 -2.92 万吨，四连降", NAVY),
        ("螺纹钢均价", "3,204 元", "元/吨，周环比 -16 元", SLATE),
        ("螺纹钢社会库存", "298.73 万吨", "周环比 +2.11%，拐点确认", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "亏损面、产量与库存的反差", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("盈利率", "247 家钢厂盈利率 7.36%，一周前为 9.52%，超过九成不赚钱"),
        ("铁水", "日均铁水 223.14 万吨（-1.35），高炉开工率 76.97%、连降"),
        ("螺纹", "周产 170.26 万吨（-2.92）、产能利用率 37.32%，处历史低位"),
        ("库存", "社库 298.73 万吨（+2.11%），产量降、库存升，需求更弱"),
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
        "盈利率",
        "247 家样本钢厂盈利率：上周 vs 本周（%）",
        source="来源：我的钢铁网（2026-12-25）。",
        punch="上周 9.52%，本周 7.36%。",
        foot="说明：盈利率为样本钢厂中盈利企业占比测算。")

    vbars(ax, [
        ("上周", 9.52, SLATE),
        ("本周", 7.36, RED),
    ], x0=0.240, base_y=0.385, max_h=0.275, width=0.200, gap=0.180,
        scale=9.52, label_size=8.8, value_size=11.5, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "本周 7.36%（环比 -2.16 个百分点），即约 92.6% 的样本钢厂不赚钱",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "日均铁水 223.14 万吨（-1.35）；高炉开工率 76.97%，高炉产能利用率 83.79%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_盈利率")


def fig3():
    fig, ax = page(
        "三层账",
        "钢厂、工地、原料：谁在亏、谁在堆、谁托底",
        source="来源：我的钢铁网（2026-12-25/26）。",
        punch="矿赚量，钢赚命，贸易商赚差价。",
        foot="说明：为产业链分工梳理，不构成买卖判断。")

    columns(ax, [
        ("钢厂", NAVY, "盈利率 7.36%",
         "247 家样本钢\n厂盈利率 7.36%，\n环比 -2.16 个\n百分点；高炉\n开工率 76.97%\n连降；日均铁水\n223.14 万吨，\n环比 -1.35 万吨。",
         "不到一成", "亏着也不敢停"),
        ("工地", RED, "库存拐点",
         "螺纹均价 3,204\n元/吨（周 -16）；\n周产 170.26 万吨\n（-2.92）、四连降；\n产能利用率\n37.32%；社库\n298.73 万吨\n（+2.11%）。",
         "库存拐点", "需求比产量弱"),
        ("原料", TEAL, "87.45 美元",
         "45 港铁矿库存\n1.69 亿吨（周\n+192.28 万吨，\n同比 +8.9%）；\n钢厂进口矿库存\n8,767.83 万吨；\n62% 指数 87.45\n美元，近非主流\n矿成本 85—95。",
         "矿价近底", "成本线托底"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
