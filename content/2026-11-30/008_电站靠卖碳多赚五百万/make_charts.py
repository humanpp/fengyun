# -*- coding: utf-8 -*-
"""
《一座电站，靠卖碳多赚了五百万》配套图表

事实口径（人民日报 2026-11-29）：
  · 中电建青海共和 50MW 塔式熔盐光热电站，首批示范项目，总投资约 12 亿元，
    3 万余面定日镜、200 余米吸热塔；今年预计发电 1.1 亿千瓦时、减排约 10.79 万吨。
  · 以 91.56 万元委托开发 CCER，拟出售 2023—2024 年约 6.3 万吨，按近百元/吨
    测算可卖 500 多万元。
  · 光热不在配额管理内，属自愿供给；重点排放单位每年最多用 CCER 抵销 5% 配额。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "一座电站，两笔收入",
        "卖电是主业，卖碳是新开的口子",
        source="来源：人民日报 2026-11-29 报道。碳收益为测算值，实际成交以交易结果为准。",
        punch="500 多万相对 12 亿不大，但它打开了一条新路。",
        foot="事实来源：年发电约 1.1 亿千瓦时、减排约 10.79 万吨；"
             "拟出售 6.3 万吨，按近百元/吨测算可卖 500 多万元。")

    card(ax, 0.045, 0.470, 0.400, 0.200, NAVY, lw=1.3)
    ax.text(0.070, 0.628, "卖电", fontsize=8.4, color=NAVY, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.565, "1.1 亿", fontsize=24.0, color=NAVY, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.505, "千瓦时／年（预计）", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.545, 0.470, 0.400, 0.200, TEAL, lw=1.3)
    ax.text(0.570, 0.628, "卖碳", fontsize=8.4, color=TEAL, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.565, "500 多万", fontsize=22.0, color=TEAL, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.505, "6.3 万吨 × 近百元／吨", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.045, 0.300, 0.900, 0.135, LIGHT, face="white")
    ax.text(0.068, 0.400, "占比不到 0.5%，但有三个隐性价值", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.358, "长期现金流、融资加分项、政策信号——「可调节的绿电」更被认可。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.322, "对光热、对储能，都是正向的。",
            fontsize=7.8, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_两笔收入")


def fig2():
    fig, ax = page(
        "光热为什么能算出碳减排",
        "因为它自带储能，能调峰",
        source="来源：基于公开技术信息的说明。",
        punch="不是「发了多少绿电」，是「在电网需要的时候发出可调节的绿电」。",
        foot="说明：本图为技术原理科普，不同技术路线（塔式、槽式、碟式）差异较大。")

    flow(ax, [
        ("定日镜聚光", "3 万余面镜子\n把阳光聚到塔顶", GRAY),
        ("熔盐储热", "热量存在熔盐里\n相当于自带储能", NAVY),
        ("按需发电", "太阳下山后\n还能发几个小时", TEAL),
        ("替代火电", "在用电高峰出力\n减排的来源", RED),
    ], y=0.590, x0=0.045, w=0.200, h=0.140, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "碳市场的两类机制", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("配额市场", "火电、钢铁、水泥等被管控企业，超额要买、节省可卖。"),
        ("自愿减排", "光热、风电、林业碳汇等，算出减排量卖给管控企业。"),
        ("5% 上限", "重点排放单位每年最多用 CCER 抵销应清缴配额量的 5%。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图2_光热的特殊之处")


def fig3():
    fig, ax = page(
        "碳价决定这门生意有多大",
        "百元上下，是供给与需求共同决定的",
        source="来源：基于公开市场信息的机制说明。价格为区间表述，不作点位判断。",
        punch="配额收紧、方法学扩容，是碳价的两个变量。",
        foot="说明：本图为价格形成机制的定性分析，不构成价格预测。")

    card(ax, 0.045, 0.470, 0.400, 0.200, TEAL, lw=1.3)
    ax.text(0.070, 0.628, "需求端", fontsize=8.4, color=TEAL, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.565, "5% 抵销空间", fontsize=17.0, color=TEAL, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.505, "配额越紧，需求越大", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.545, 0.470, 0.400, 0.200, SLATE, lw=1.3)
    ax.text(0.570, 0.628, "供给端", fontsize=8.4, color=SLATE, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.565, "方法学范围", fontsize=17.0, color=SLATE, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.505, "越严格，可开发项目越少", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.045, 0.300, 0.900, 0.135, LIGHT, face="white")
    ax.text(0.068, 0.400, "对普通人的三层影响", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.358, "短期不影响电费；长期会影响钢铁、水泥、化工等基础材料的价格。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.322, "碳市场正在从「政策工具」变成「有价格的交易市场」。",
            fontsize=7.8, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图3_碳市场的机制")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
