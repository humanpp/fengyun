# -*- coding: utf-8 -*-
"""《塑料涨了 46%，澄海的玩具报价从 5 块涨到 9 块》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "澄海的分量",
        "5 万家企业，35 万款产品",
        source="来源：钜亨网 2026-11-16；行业公开资料。",
        punch="优势不是便宜，是快和全。",
        foot="说明：企业数为含模具、塑胶、电子、包装、物流的配套口径。")

    kpi_row(ax, [
        ("相关企业", "超 5 万家", "含模具、电子、包装", NAVY),
        ("从业人员", "超 20 万", "集群口径", SLATE),
        ("展示产品", "35 万款", "来自 7,187 家制造商", TEAL),
        ("全球出口占比", "70%—75%", "中国玩具出口", RED),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么别人搬不走", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("模具", "周边大量模具厂，开模快、改模快。"),
        ("塑胶", "注塑、喷涂、装配一条龙。"),
        ("电子", "声光、语音、蓝牙模块本地配套。"),
        ("上游", "印度、越南的模具、马达、电子件仍依赖中国。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_澄海的分量")


def fig2():
    fig, ax = page(
        "ABS 涨了 46%",
        "不是需求好，是原料贵",
        source="来源：三个皮匠报告 2026；行业价格监测。",
        punch="塑料的价格跟石油高度相关。",
        foot="说明：ABS 为华东普通注塑级均价，牌号不同差异较大。")

    vbars(ax, [
        ("2 月\n（千元/吨）", 9.0, GRAY),
        ("4 月\n（千元/吨）", 13.15, RED),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.160, gap=0.180,
        scale=15.0, label_size=8.2, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "中东地缘冲突推涨原油，布伦特维持 100 美元/桶附近", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "一套玩具报价从 5—6 元涨到 8—9 元；PMMA 同期涨 42.91%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_报价单的结构")


def fig3():
    fig, ax = page(
        "三层结构",
        "头部做 IP，中部做代工，底部被淘汰",
        source="来源：行业报告与公开资料 2026。",
        punch="集群的价值在于它同时容纳三层。",
        foot="说明：成本占比为积木品类通用参考区间，各品类差异较大。")

    columns(ax, [
        ("成本结构", NAVY, "原料 30%—40%",
         "模具摊销\n10%—20%。\n\n人工与装配\n10%—15%。\n\n包装与印刷\n8%—12%。\n\n工厂利润\n8%—15%。",
         "含义", "原料涨 46%，\n报价就得涨五成。"),
        ("模具费", RED, "3—8 万/套",
         "IP 联名款开模费。\n\n按首批订单量摊。\n\n1 万套 → 每套 3—8 元。\n\n10 万套 →\n每套 0.3—0.8 元。",
         "结果", "小单成本高，\n小单快反靠摊薄。"),
        ("分层", TEAL, "三层",
         "头部做 IP、\n做品牌、做溢价。\n\n中部做代工、\n拼成本、拼交期。\n\n底部拼价格、\n被淘汰。",
         "趋势", "利润往\nIP 与品牌集中。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层结构")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
