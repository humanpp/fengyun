# -*- coding: utf-8 -*-
"""《中山小榄一年造近800万套智能锁，均价却跌破1000元》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "智能门锁：2026 年量额双降",
        source="来源：行业研究机构报告（2026-12）。",
        punch="均价跌破 1,000 元，小榄年产近 800 万套。",
        foot="说明：为行业统计口径，不同机构数据存在差异。")

    kpi_row(ax, [
        ("上半年零售量", "743 万套", "同比 -18.1%", NAVY),
        ("上半年零售额", "74 亿元", "同比 -22.7%", RED),
        ("全渠道均价", "996 元/套", "同比 -5.6%，跌破千元", SLATE),
        ("小榄年产量", "近 800 万套", "三大集群合计占全国 82%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么量额双降：三件事叠在一起", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("补贴退", "2025 年以旧换新把高端锁卖爆，补贴退坡后高端需求回落"),
        ("交房慢", "新房精装配套与收房换锁减少，To B 需求下滑"),
        ("价格战", "白牌多、产品同质，千元以下销量占比升到 78.8%"),
        ("成本涨", "存储芯片涨价，整机物料成本 120—130 元，两头挤压毛利"),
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
        "两年对比",
        "智能门锁全渠道零售量（万套）",
        source="来源：行业研究机构报告（2026-12）。",
        punch="2025 年 1,951 万套 → 2026 年预计 1,650 万套。",
        foot="说明：2026 年为预测中值（区间 1,600—1,680 万套）。")

    vbars(ax, [
        ("2025 年", 1951, SLATE),
        ("2026 年预计", 1650, RED),
    ], x0=0.230, base_y=0.385, max_h=0.275, width=0.210, gap=0.180,
        scale=2200.0, label_size=8.6, value_size=11.0, unit=" 万套")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "2025 年靠补贴撑住额，2026 年连额也降了",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "2025 年零售额 212 亿元、均价涨 5.6%；2026 年预计零售额 169—176 亿元。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_零售量")


def fig3():
    fig, ax = page(
        "三层账",
        "智能锁这条链：芯片、锁体、品牌",
        source="来源：行业研究机构报告（2026-12）、公开资料。",
        punch="上游涨、下游降，中间这一层最难受。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("上游", NAVY, "芯片与模组",
         "主控芯片、\n存储芯片、\n指纹模组、\n电机、线路板；\n存储涨价，\n模组成本上行；\n整机物料\n120—130 元。",
         "变化", "成本往上走"),
        ("中游", RED, "锁体与整机",
         "小榄等集群：\n锁体、锁芯、\n面板、整机；\n配套齐全、\n交付快；\n新国标 C 级\n锁芯、防电磁\n攻击，白牌\n要重做试验。",
         "变化", "门槛抬高"),
        ("下游", TEAL, "品牌与渠道",
         "线上比价、\n线下安装；\n千元以下占\n78.8%；\n品牌靠信任\n和售后溢价；\n出口市场\n增长 10.9%。",
         "变化", "价格下移"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
