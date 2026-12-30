# -*- coding: utf-8 -*-
"""《铁矿石跌到612元四年新低，港口还堆着1.79亿吨》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "铁矿石：价格、库存、成本",
        source="来源：上海东亚期货（2026-12-25）、我的钢铁网（2026-12-25）.",
        punch="跌到四年新低，港口还堆着 1.79 亿吨。",
        foot="说明：价格为主力合约与远期现货指数口径。")

    kpi_row(ax, [
        ("主力合约低点", "612 元", "12 月 24 日盘中，近四年新低", RED),
        ("12 月 25 日收盘", "625.5 元", "涨 0.48%", NAVY),
        ("47 港库存", "1.79 亿吨", "周增 192.28 万吨，同比 +10.1%", SLATE),
        ("62% 澳粉指数", "87.45 美元", "干吨，接近非主流矿成本", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么「越跌越堆」", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("供给", "全球铁矿石发运量回升至 3,517.20 万吨；澳巴七港库存 1,243.6 万吨（+58.6）"),
        ("需求", "日均铁水 223.14 万吨（-1.35），连续第二周回落；钢厂盈利率 7.36%"),
        ("库存", "47 港库存 17,858.09 万吨（+192.28）；45 港 16,991.22 万吨（+204.03）"),
        ("成交", "12 月 25 日主港现货成交 54.0 万吨（环比 -40.33%）；远期现货 -89.95%"),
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
        "港口库存",
        "铁矿石港口库存（万吨）",
        source="来源：上海东亚期货（2026-12-25）。",
        punch="47 港 1.79 亿吨，同比多了一成。",
        foot="说明：47 港与 45 港为不同统计范围口径，不可直接相加。")

    vbars(ax, [
        ("47 港库存", 17858.09, RED),
        ("45 港库存", 16991.22, NAVY),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.240, gap=0.180,
        scale=19000.0, label_size=8.6, value_size=10.8, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "47 港 17,858.09 万吨（周 +192.28 万吨，同比 +10.1%）；45 港 16,991.22 万吨（周 +204.03 万吨）",
            fontsize=7.8, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "澳巴七港库存 1,243.6 万吨（+58.6）；全球发运 3,517.20 万吨回升。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_港口库存")


def fig3():
    fig, ax = page(
        "三层账",
        "矿山、贸易商、钢厂：谁在走量、谁在扛库存",
        source="来源：上海东亚期货、我的钢铁网（2026-12-25）。",
        punch="三家都不轻松，最难受的是中间那层。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("矿山", NAVY, "3,517 万吨",
         "全球铁矿石\n发运 3,517.20\n万吨回升；\n澳巴七港仓库\n1,243.6 万吨\n（+58.6）；\n62% 澳粉指数\n87.45 美元；\n价格下跌，\n成本低的矿\n还能走量。",
         "走量", "低成本撑住"),
        ("贸易商", RED, "1.79 亿吨",
         "港口库存 47 港\n17,858.09 万吨\n（+192.28）；\n45 港 16,991.22\n万吨（+204.03）；\n同比 +10.1%；\n12 月 25 日主港\n现货成交 54.0\n万吨、环比\n-40.33%；\n库存越堆越高。",
         "背库存", "跌价里最难"),
        ("钢厂", TEAL, "7.36%",
         "日均铁水 223.14\n万吨（-1.35），\n连续第二周回落；\n247 家钢厂\n盈利率 7.36%\n（-2.16 个\n百分点）；\n进口矿库存\n8,767.83 万吨，\n可用 23 天。",
         "熬利润", "按需采购"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
