# -*- coding: utf-8 -*-
"""《风电主轴毛利从 -25% 修到 24%，卡在精加工这 1 到 2 年》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "一年，从卖一根亏一根到赚钱",
        "铸造主轴的四个数",
        source="来源：华泰证券（2026）、金雷股份 2026 年半年报交流会。",
        punch="毛利率的 48 个点，长在精加工那里。",
        foot="说明：渗透率为机构预测，销量与均价为某龙头铸造主轴口径。")

    kpi_row(ax, [
        ("毛利率", "-25% → 23.56%", "2024 → 2025", RED),
        ("均价", "0.86 万元/吨", "前一年 0.71 万", NAVY),
        ("销量", "8.54 万吨", "同比 +152.5%", TEAL),
        ("产能利用率", "83%", "2026 年铸造主轴", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么供给放不出来", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=1.0, zorder=7)
    rows = [
        ("格局", "金雷、通裕、振宏三家，CR3 超过 50%"),
        ("扩产", "精加工扩产周期 1 到 2 年，还要单独分线"),
        ("壁垒", "技术、客户认证、资金三重，新进者难切"),
        ("客户", "主轴装上去 15 到 20 年，整机厂不敢轻易换"),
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
        "铸造替代锻造",
        "渗透率三年走完一大截",
        source="来源：华泰证券、新浪财经（2026）。",
        punch="机型越大，越只能用铸的。",
        foot="说明：渗透率为铸造主轴占风电主轴的比例，机构预测值。")

    vbars(ax, [
        ("2025 年\n（%）", 46, SLATE),
        ("2026 年\n（%）", 57, NAVY),
        ("2027 年\n（%）", 62, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=72.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "对应需求：35.3 万吨 → 46.7 万吨 → 52.4 万吨", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条为铸造主轴渗透率，单位 %；柱高按 72 归一，数值已标在柱顶。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_精加工")


def fig3():
    fig, ax = page(
        "三道门槛",
        "为什么不锈钢铸件厂切不进来",
        source="来源：行业访谈与券商研报整理。",
        punch="精加工不够，装上去跑几个月就出问题。",
        foot="说明：为一般性描述，不指向具体企业。")

    columns(ax, [
        ("铸件厂", RED, "会浇，不会磨",
         "轮毂、底座\n\n是结构件，\n看强度。\n\n主轴是传动件，\n\n看同轴度和\n疲劳寿命。\n\n不是一套东西。",
         "门槛", "要单独分线，\n要重新试。"),
        ("精加工", NAVY, "周期 1 到 2 年",
         "设备要专门配，\n\n装夹、找正、\n切削参数靠试。\n\n能调参、能看\n刀纹的师傅少。\n\n扩产不是加钱\n就行的事。",
         "结果", "有订单，\n没产能。"),
        ("认证", TEAL, "试几年再放量",
         "西门子歌美飒\n\n海上订单起量。\n\n维斯塔斯\n2027 财年给 10%，\n\n2028 财年 20%。\n\n进名单比\n拿份额更难。",
         "特点", "换供应商\n比换设备难。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三道门槛")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
