# -*- coding: utf-8 -*-
"""《钒液流造价是锂电 2 倍，却要靠 25 年寿命回本》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "初始投资高，全生命周期低",
        "2026 年全钒液流的四个数",
        source="来源：全球储能网（2026）、中国钒荣网（2026）。",
        punch="初始投资高，但用得久、旧了还值钱。",
        foot="说明：EPC 与循环寿命为行业口径，项目间差异较大。")

    kpi_row(ax, [
        ("4h 钒液流 EPC", "2.064 元/Wh", "锂电 0.971 元/Wh", RED),
        ("循环寿命", "2 万次", "设计寿命 25—30 年", NAVY),
        ("电解液残值", "70%", "锂电约 20%", TEAL),
        ("装机占比", "约 0.3%", "新型储能口径", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "成本差在两块：容量与功率", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("容量", "钒液流约 1,300 元/千瓦时，锂电约 450 元/千瓦时"),
        ("功率", "钒液流约 4,000 元/千瓦，锂电约 2,000 元/千瓦"),
        ("核心", "电解液占系统成本 40%—60%，价格直接绑钒"),
        ("对照", "2025 年投标均价：钒液流 2.28 元、锂电 0.536 元/Wh"),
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
        "片钒价格",
        "一年之内上下两成",
        source="来源：新能源网（2026）。",
        punch="技术优势是稳定，成本却绑在一个波动的商品上。",
        foot="说明：为 2026 年国内片钒价格口径，单位元/吨。")

    vbars(ax, [
        ("年初高点\n（元/吨）", 85000, RED),
        ("6 月长单\n（元/吨）", 75000, NAVY),
        ("6 月散货\n（元/吨）", 72500, TEAL),
    ], x0=0.115, base_y=0.385, max_h=0.275, width=0.135, gap=0.110,
        scale=90000.0, label_size=8.0, value_size=10.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "钢铁占钒需求七成以上，全钒液流只占一成出头", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位元/吨，为 2026 年 1—9 月国内片钒价格；柱高按 90,000 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_钒价")


def fig3():
    fig, ax = page(
        "三种视角",
        "谁在等刚需那天",
        source="来源：公开资料整理。",
        punch="它真正的竞争对手，不是锂电，是时间。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("投资方", NAVY, "算的是 25 年",
         "4 小时钒液流\n\nEPC 2.064 元。\n\n锂电 0.971 元。\n\n但钒液流循环\n\n2 万次、\n寿命 25 年，\n\n残值 70%。",
         "前提", "钱要够长，\n回收期要够长。"),
        ("钒与电解液", RED, "被钢铁定价",
         "钢铁占需求\n\n七成以上，\n储能只占一成。\n\n钒年初 8.5 万，\n\n年中 7 万上方。\n\n电解液占成本\n四成到六成。",
         "波动", "钒价一动，\n账就得重算。"),
        ("设备与运维", TEAL, "新活没人干",
         "标准只有\n\n术语和通用\n技术条件，\n\n缺电站级\n验收规范。\n\n专业运维机构\n\n也不足。",
         "机会", "谁先做标准，\n谁先做运维。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三种视角")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
