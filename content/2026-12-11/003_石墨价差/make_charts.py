# -*- coding: utf-8 -*-
"""《石墨出口 1.4 万一吨，进口 5.5 万一吨》配套图表

事实口径：
  · 2026-10 人造石墨出口 52,800 吨、均价 14,046 元/吨；进口 1353 吨、均价 55,558 元/吨。
  · 2026 年负极产量预计 394 万吨 +50%，人造石墨占 92%。
  · 负极用针状焦 127.73 万吨、进口焦 81.75 万吨。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, vbars, columns)


def fig1():
    fig, ax = page(
        "两个均价",
        "2026 年 10 月人造石墨的四个数",
        source="来源：中国海关与 SMM 数据，经 SMM 分析 2026-11-27。",
        punch="量上差 39 倍，价上差 4 倍。",
        foot="说明：海关算术均价受产品结构影响极大，不等同于同类产品价差。")

    kpi_row(ax, [
        ("出口量", "52,800 吨", "同比 +20%", NAVY),
        ("出口均价", "14,046 元", "每吨，同比 +14.9%", SLATE),
        ("进口量", "1353 吨", "同比增近 140%", TEAL),
        ("进口均价", "55,558 元", "每吨，仍是出口的 4 倍", RED),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "出口的和进口的，不是同一种东西", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("出口的", "普通功率、常规粒度、大路货，价格由成本加合理利润决定。"),
        ("进口的", "高纯、各向同性、特种规格，价格由工艺窗口与批次一致性决定。"),
        ("关键", "占主导不等于能定价；能定价靠「客户不敢换」。"),
        ("一句话", "就像出口钢材、进口航空铝材，都是金属，不能按吨比价。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_两个均价")


def fig2():
    fig, ax = page(
        "四倍的价差",
        "人造石墨进出口均价（元/吨）",
        source="来源：中国海关与 SMM 数据，2026 年 10 月。",
        punch="四倍不是被卡，是产品结构不同。",
        foot="说明：进口基数较小，月度波动大，单月数据不宜外推。")

    vbars(ax, [
        ("出口均价", 14046, SLATE),
        ("进口均价", 55558, RED),
    ], x0=0.160, base_y=0.385, max_h=0.275, width=0.140, gap=0.120,
        scale=55558.0, label_size=9.0, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "出口那一侧的价格，比国内主流还低一档", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "国内中端人造石墨主流价 26,700—35,200 元/吨，出口均价 14,046 元/吨。海外客户买中国石墨图的是便宜、量大、交期稳。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_四倍的价差")


def fig3():
    fig, ax = page(
        "三层结构",
        "量、价、原料，三层各差一截",
        source="来源：中国海关与 SMM 2026；我的钢铁网 2026-12-09；负极材料月报 2026-11。",
        punch="两头都在「低卖高买」。",
        foot="说明：高端石墨与负极用石墨并非同一市场，仅作结构对比。")

    columns(ax, [
        ("量", NAVY, "绝对主导",
         "出口 52,800 吨\n进口 1353 吨\n差 39 倍\n全球石墨产能\n中国占绝对主导",
         "这一层是赢的", "产能从来\n不是瓶颈"),
        ("价", RED, "完全被动",
         "出口均价 1.4 万\n进口均价 5.55 万\n差 4 倍\n高端靠客户认证\n不靠产能换",
         "这一层是输的", "能供货\n不等于能定价"),
        ("原料", TEAL, "四成靠外",
         "负极产量 394 万吨\n同比增 50%\n针状焦 127.73 万吨\n进口焦 81.75 万吨\n约占四成",
         "这一层最该警惕", "产品卖中低端\n原料买高端焦"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三层结构")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
