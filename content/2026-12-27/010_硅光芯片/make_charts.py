# -*- coding: utf-8 -*-
"""《全球份额13%的硅光芯片公司，上市首日涨197%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "硅光芯片：份额、市值、营收、订单",
        source="来源：华尔街见闻（2026-12-26）。",
        punch="13% 的全球份额，45 亿元的在手订单。",
        foot="说明：市值与股价为 12 月 25 日上市首日数据。")

    kpi_row(ax, [
        ("全球市场份额", "13%", "2025 年，位列全球第二", RED),
        ("上市首日市值", "419 亿元", "开盘后总市值突破", NAVY),
        ("前三季度营收", "11.77 亿元", "2026 年前三季度，同比 +286.26%", SLATE),
        ("在手订单", "45.25 亿元", "截至 2026 年 8 月末", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "市场在抢什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("发行", "发行价 88.70 元/股；12 月 25 日科创板上市，开盘 322 元/股、涨 263.02%"),
        ("首日", "收盘涨 197%；总市值突破 419 亿元；中一签 500 股浮盈约 11.67 万元"),
        ("业绩", "2026 年前三季度营收 11.77 亿元、同比 +286.26%；8 月末在手订单 45.25 亿元"),
        ("赛道", "硅光：把光器件集成到硅基芯片上，面向 800G、1.6T 及更高速率光模块"),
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
        "首日涨幅",
        "上市首日：开盘涨幅与收盘涨幅（%）",
        source="来源：华尔街见闻（2026-12-26）。",
        punch="开盘涨 263%，收盘涨 197%。",
        foot="说明：发行价 88.70 元/股，开盘价 322 元/股。")

    vbars(ax, [
        ("开盘涨幅", 263.02, RED),
        ("收盘涨幅", 197.0, NAVY),
    ], x0=0.240, base_y=0.385, max_h=0.275, width=0.200, gap=0.180,
        scale=280.0, label_size=8.8, value_size=11.5, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "发行价 88.70 元 → 开盘 322 元（+263.02%）→ 收盘 +197%，市值突破 419 亿元",
            fontsize=7.9, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "中一签（500 股）按开盘价计浮盈约 11.67 万元；仅作事实陈述，不构成投资建议。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_首日涨幅")


def fig3():
    fig, ax = page(
        "三层账",
        "光芯片、光模块、设备：谁最稀缺",
        source="来源：华尔街见闻（2026-12-26）。",
        punch="最稀缺的不是模块，是芯片。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("光芯片", NAVY, "13%",
         "羲禾科技 2025\n年全球光芯片\n份额约 13%，\n位列第二；\n2026 年前三季\n营收 11.77 亿元\n（+286.26%）；\n8 月末在手\n订单 45.25\n亿元；客户\n认证周期长、\n替换成本高。",
         "13% 份额", "最稀缺的一环"),
        ("光模块", RED, "800G/1.6T",
         "AI 数据中心\n推动 800G、\n1.6T 光模块\n放量；模块厂\n向上游抢光\n芯片、向下游\n面对云厂商\n压价；把光\n芯片做成模块，\n赚组装与客户\n认证的钱。",
         "组装与认证", "两头受挤"),
        ("设备", TEAL, "扩产",
         "光芯片扩产，\n需要光刻、\n刻蚀、镀膜、\n封装测试等\n设备与材料；\n设备厂赚的\n是「扩产」\n的钱；硅光\n把光器件\n集成到硅片，\n工艺要求更高。",
         "卖铲子", "扩产先受益"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
