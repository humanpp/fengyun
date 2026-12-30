# -*- coding: utf-8 -*-
"""《11月买了104.75万吨锂辉石，碳酸锂进口却少了13%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "11 月锂电原料进口：矿与盐的反向",
        source="来源：上海有色网（2026-12）、我的钢铁网（2026-12-25）。",
        punch="矿买得更多，买的是更便宜的原矿。",
        foot="说明：锂辉石为实物量口径；环比为 11 月对 10 月。")

    kpi_row(ax, [
        ("锂辉石进口", "104.75 万吨", "11 月，环比 +4.30%", NAVY),
        ("碳酸锂进口", "26,981 吨", "11 月，环比 -13%、同比 +22%", RED),
        ("锂辉石精矿", "65.30 万吨", "环比 -2.99%", SLATE),
        ("锂辉石原矿", "39.46 万吨", "环比 +19.12%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "11 月进口账：三个反向", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("矿", "锂辉石 104.75 万吨（+4.30%），折约 8.04 万吨碳酸锂当量"),
        ("结构", "精矿 65.30 万吨（-2.99%）、原矿 39.46 万吨（+19.12%）"),
        ("盐", "碳酸锂进口 26,981 吨（-13%）；国内 11 月产量约 10.5 万吨（+4.4%）"),
        ("库存", "港口锂矿库存 41 万吨，环比降 1.6 万吨；锂盐厂为 2027 年一季度备货"),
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
        "原矿占比",
        "锂辉石进口结构：10 月 vs 11 月（%）",
        source="来源：上海有色网（2026-12）。",
        punch="原矿占比从 32.98% 升到 37.67%。",
        foot="说明：精矿占比按原矿占比倒算，四舍五入。")

    vbars(ax, [
        ("10 月精矿", 67.02, NAVY),
        ("11 月精矿", 62.33, SLATE),
        ("10 月原矿", 32.98, RED),
        ("11 月原矿", 37.67, TEAL),
    ], x0=0.090, base_y=0.385, max_h=0.275, width=0.150, gap=0.080,
        scale=70.0, label_size=8.4, value_size=11.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "精矿进口 65.30 万吨（-2.99%），原矿 39.46 万吨（+19.12%）；原矿占比 32.98% → 37.67%",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "碳酸锂进口 26,981 吨（-13%）；1—11 月累计进口 32.3 万吨、同比 +48%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_原矿占比")


def fig3():
    fig, ax = page(
        "三层账",
        "矿端、锂盐端、政策端：谁在松、谁在紧",
        source="来源：上海有色网、我的钢铁网、金十数据（2026-12）。",
        punch="资源赚周期，制造赚加工费。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("矿端", NAVY, "910.2 万吨",
         "1—11 月锂辉石\n进口 910.2 万吨，\n同比 +30.8%；\n11 月 104.75 万吨\n（+4.30%）；\n精矿 -2.99%、\n原矿 +19.12%；\n港口库存 41 万吨，\n环比 -1.6 万吨。",
         "买原矿", "量增价降"),
        ("锂盐端", RED, "10.5 万吨",
         "11 月碳酸锂产量\n约 10.5 万吨、\n环比 +4.4%；\n进口 26,981 吨、\n环比 -13%；\n现货 91,000 元/\n吨（-2,000）；\n外采冶炼利润\n逼近盈亏线。",
         "盐价跌", "利润被压"),
        ("变数", TEAL, "2027 年 1 月",
         "津巴布韦拟要求\n出口硫酸锂，\n并称可能对部分\n矿商继续发许可；\n四川永杉 3 万吨\n电池级碳酸锂\n项目环评获批，\n总投资约\n12.75 亿元。",
         "许可未定", "扩产继续"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
