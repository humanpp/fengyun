# -*- coding: utf-8 -*-
"""《AI 服务器耗锡是普通 8 倍，全球只占 0.7%》配套图表

事实口径：
  · 12-08 现货 1# 锡 329250 元/吨，周涨 6.70%；LME 库存 3405 吨、上期所 3192 吨。
  · 华泰期货 2026-12-06：AI 增量 0.25 万吨占 0.7%；汽车电子 0.28—0.33 万吨；
    光伏装机 655GW→556GW，焊带用锡减 0.45—0.84 万吨；全球消费同比 -2.2%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, vbars)


def fig1():
    fig, ax = page(
        "八个倍数与一个零头",
        "2026 年锡的四个关键数字",
        source="来源：长江有色金属网 2026-12-08；华泰期货锡年度报告 2026-12-06。",
        punch="单机 8 倍、全局 0.7%，两个数同时成立。",
        foot="说明：价格为时点数据；占比为机构测算口径。")

    kpi_row(ax, [
        ("现货 1# 锡", "32.9 万元", "12 月 8 日均价，周涨 6.7%", RED),
        ("AI 服务器耗锡", "8 倍", "相对传统服务器单机", NAVY),
        ("AI 占全球消费", "0.7%", "全年增量约 0.25 万吨", TEAL),
        ("LME 锡库存", "3405 吨", "近六年低位", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "把加项和减项摆在一起", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("加丨AI 服务器", "0.25 万吨，占全球消费 0.7%，2030 年才到 7%。"),
        ("加丨汽车电子", "0.28 万到 0.33 万吨，比 AI 那一项还多一点。"),
        ("减丨光伏焊带", "装机 655GW 降到 556GW，用锡减 0.45 万到 0.84 万吨。"),
        ("净丨全球消费", "同比降 2.2%，连续第二年负增长。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.212, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_八个倍数与一个零头")


def fig2():
    fig, ax = page(
        "装机降了，锡就少了",
        "全球光伏新增装机（GW）",
        source="来源：华泰期货锡年度报告 2026-12-06。",
        punch="一个减项，抵掉两个加项还有余。",
        foot="说明：装机为机构测算口径，年度间存在修订。")

    vbars(ax, [
        ("2025 年", 655, NAVY),
        ("2026 年", 556, RED),
    ], x0=0.100, base_y=0.300, max_h=0.330, width=0.140, gap=0.100,
        scale=655.0, label_size=9.0, value_size=13.0, unit="GW")

    card(ax, 0.520, 0.230, 0.435, 0.420, LIGHT, face=PALE)
    ax.text(0.543, 0.612, "三个买家，三种处境", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.543, 0.932], [0.594, 0.594], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("AI 服务器", "增量小、增速快，决定估值不决定平衡表。", RED),
        ("汽车电子", "增量比 AI 大，但故事没那么响。", NAVY),
        ("光伏焊带", "装机一降就减量，是今年最大的减项。", TEAL),
        ("传统消费", "淡季刚需，涨价传导不到终端。", SLATE),
    ]
    y = 0.556
    for tag, text, col in rows:
        ax.text(0.543, y, tag, fontsize=7.8, color=col, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.543, y - 0.034, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.086

    save(fig, "图2_装机降了锡就少了")


def fig3():
    fig, ax = page(
        "价格站在什么上面",
        "三个支点，一个都不是需求",
        source="来源：长江有色金属网 2026-12-08；华泰期货 2026-12-06。",
        punch="仓库里不到 7000 吨，不够全球用一周。",
        foot="说明：库存为交易所显性库存，不含隐性库存。")

    card(ax, 0.045, 0.280, 0.900, 0.360, LIGHT, face="white")
    ax.text(0.068, 0.612, "四个条件，分别指向不同的结论", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.594, 0.594], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("库存", "LME 3405 吨、上期所 3192 吨，处 2022 年四季度以来低位。", NAVY),
        ("矿端", "缅甸佤邦复产到产能 40%—50%，印尼 3000 吨滞港待发。", RED),
        ("加工费", "锡精矿加工费低位、废锡偏紧，冶炼厂没有降价空间。", TEAL),
        ("需求", "全球消费同比降 2.2%，AI 只占 0.7%，撑不住价格。", SLATE),
    ]
    y = 0.556
    for tag, text, col in rows:
        ax.text(0.068, y, tag, fontsize=8.2, color=col, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.4, color=DARK,
                ha="left", va="center", zorder=7)
        y -= 0.078

    save(fig, "图3_三个支点")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
