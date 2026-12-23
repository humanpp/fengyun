# -*- coding: utf-8 -*-
"""《海上风电最赚钱的一段：海缆毛利率 45% 到 55%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "电压越高，毛利越厚",
        "2026 年海缆的四个数",
        source="来源：东吴证券（2026）、三个皮匠报告（2026）。",
        punch="毛利率最后流向最难被替代的那一段。",
        foot="说明：毛利率为开标口径，市场规模为机构预测值。")

    kpi_row(ax, [
        ("500kV 毛利", "45%—55%", "柔直与交流海缆", RED),
        ("220kV 毛利", "35%—40%", "送出海缆基本盘", NAVY),
        ("2026E 市场", "96 亿元", "2025 年约 70 亿元", TEAL),
        ("2030E 市场", "240 亿元", "年均复合约 28%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么高压海缆更赚钱", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("壁垒", "高压绝缘、大长度连续生产良率、敷设与运维能力"),
        ("需求", "离岸距离增加、电压等级升级同时发生"),
        ("订单", "东方电缆在手 184.1 亿元，其中海缆与高压缆 103.9 亿元"),
        ("节奏", "中天科技 121 亿元，亨通订单排产到 2027—2028 年"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "海缆市场规模",
        "六年从 70 亿元到 240 亿元",
        source="来源：东吴证券（2026）。",
        punch="卖得多不是关键词，卖得贵才是。",
        foot="说明：2025 年为实际值，2026E 与 2030E 为机构预测值，单位亿元。")

    vbars(ax, [
        ("2025 年\n（亿元）", 70, SLATE),
        ("2026E\n（亿元）", 96, NAVY),
        ("2030E\n（亿元）", 240, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=270.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "2026—2030 年均复合增速约 28%，驱动来自离岸距离与电压等级", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位亿元，为海缆市场规模口径，柱高按 270 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_市场与毛利")


def fig3():
    fig, ax = page(
        "三段生意",
        "谁在赚这段毛利",
        source="来源：公开报道与行业资料整理。",
        punch="这根缆的护城河，从车间一直延伸到海上。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("海缆厂", NAVY, "拿高压订单",
         "220kV 在\n35%—40%。\n\n500kV 与\n±500kV 柔直\n\n在 45%—55%。\n\n高压等级\n\n拼的是业绩\n和认证。",
         "关键", "做过的公里数\n就是门槛。"),
        ("铺缆船", RED, "第二道门槛",
         "深远海离岸\n超 50 公里、\n\n水深超 50 米。\n\n铺缆船要\n载缆量大、\n\n动力定位准、\n能双缆同敷。",
         "节奏", "装备升级\n领先装机。"),
        ("配套件", TEAL, "跟着升级",
         "高压绝缘料、\n\n阻水带、\n铠装钢丝、\n\n海缆接头。\n\n等级每上一档\n\n都要重做验证。",
         "机会", "国产化跟着\n海缆一起走。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三段生意")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
