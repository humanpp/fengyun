# -*- coding: utf-8 -*-
"""《0.1 毫米的钻针卖到 50 块，一根钻头卡住 AI 主板》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "三个乘数",
        "单板孔数 × 单孔用针 × 单针寿命",
        source="来源：同花顺 2026；三个皮匠报告 2026。",
        punch="钻针消耗是几何级数增长，不是线性增长。",
        foot="说明：单针寿命为行业口径区间，随板材与工况变化。")

    kpi_row(ax, [
        ("普通钻针寿命", "8,000—10,000 孔", "单支", NAVY),
        ("AI 厚板微钻", "数百—1,000 孔", "单支", RED),
        ("厚径比", "30—50 倍", "传统 10—15 倍", SLATE),
        ("AI 厚板单孔", "4 根针", "分段钻接力", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么 AI 这么费钻针", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("层数", "普通服务器 12—20 层，AI 板 48—78 层。"),
        ("厚度", "板更厚，孔更深，排屑更难、针更易断。"),
        ("分段", "3 毫米板一根针，8 毫米厚板要 4 根接力。"),
        ("结果", "单板孔数增加 × 单孔用针增加 × 寿命缩短。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_三个乘数")


def fig2():
    fig, ax = page(
        "材料越硬，针越费",
        "M9 让单针寿命掉到一百孔",
        source="来源：同花顺 2026；先进院测算。",
        punch="技术升级在这里不是省成本，是加成本。",
        foot="说明：单支钻针有效加工孔数为特定板材口径。")

    vbars(ax, [
        ("M7/M8 级\n（孔/支）", 750.0, NAVY),
        ("M9 级\n（孔/支）", 150.0, RED),
    ], x0=0.180, base_y=0.385, max_h=0.275, width=0.150, gap=0.160,
        scale=900.0, label_size=8.2, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "M9 = 石英布 + 特种碳氢树脂 + HVLP 铜箔", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "石英布二氧化硅含量 99.9% 以上，玻纤密度和硬度更高，针磨损更快。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_材料越硬针越费")


def fig3():
    fig, ax = page(
        "供给端",
        "日系棒材在收缩，国产在窗口里",
        source="来源：同花顺 2026；行业公开报道。",
        punch="不是做不出来，是以前没人急着换。",
        foot="说明：历史数据来源：同花顺；占比与时间节点为公开口径。")

    columns(ax, [
        ("原料", RED, "钨钢棒材",
         "高端微钻的核心\n原料是超细\n钨钢棒材。\n\n长期由日本\n住友、京瓷主导。\n\n2026 年以来\n头部供应商\n不再接新长协单。",
         "原因", "扩产 18—24 个月，\n成本竞争力下降。"),
        ("替代", NAVY, "国产窗口",
         "过去国产棒材\n导入缓慢，\n因为客户有\n日本货可用。\n\n现在海外收缩，\n倒逼下游\n加速国产验证。",
         "节点", "0.20 毫米规格\n2026 年内\n大概率跑通。"),
        ("绕道", TEAL, "涂层",
         "CVD 金刚石涂层\n寿命提升\n4.5—15 倍。\n\n涂层钻针占比\n2024 年 31%，\n2025 年 39.4%，\n目标 2030 年 51.6%。",
         "作用", "棒材解决前\n最现实的缓冲。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_供给端")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
