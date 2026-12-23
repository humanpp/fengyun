# -*- coding: utf-8 -*-
"""《一根 AI 铜缆降价 14%，毛利从 38% 掉到 28%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "量在涨，价在让",
        "2026 年上半年高速铜缆的四个数",
        source="来源：公司公开披露、经济观察网（2026-11）、和讯（2026-10）。",
        punch="价降 14%，成本也降 14%，单品毛利暂时守住。",
        foot="说明：为单一企业披露口径，不代表全行业水平。")

    kpi_row(ax, [
        ("224Gbps 均价", "3.56 元/米", "同比 −14.17%", RED),
        ("112Gbps 均价", "1.49 元/米", "同比 −19.42%", NAVY),
        ("224G 单位成本", "2.26 元/米", "同比 −14.14%", TEAL),
        ("线缆毛利率", "27.94%", "2024 年 38.08%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么让价", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("客户", "前五大客户占销售 83.45%，第一大客户占 47.15%"),
        ("格局", "方案由安费诺、莫仕、泰科主导，安费诺既是客户又是对手"),
        ("成本", "银、铜等导体和胶料价格上涨"),
        ("产能", "利用率从 2023 年 110% 回落到 93.93%"),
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
        "高速通信线缆毛利率",
        "一年半掉 10 个百分点",
        source="来源：公司公开披露（2024—2026H1）。",
        punch="量大了，价就让了。",
        foot="说明：为高速通信线缆业务口径，单位 %。")

    vbars(ax, [
        ("2024 年\n（%）", 38.08, SLATE),
        ("2025 年\n（%）", 34.14, NAVY),
        ("2026H1\n（%）", 27.94, RED),
    ], x0=0.115, base_y=0.385, max_h=0.275, width=0.135, gap=0.110,
        scale=45.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "2026 年上半年公司主营业务毛利率 26.51%，前一年为 31.53%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位为 %，为高速通信线缆业务毛利率，柱高按 45 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_毛利曲线")


def fig3():
    fig, ax = page(
        "三种角色",
        "谁定义标准，谁赚制造",
        source="来源：公开资料整理。",
        punch="定价权从不属于最忙的那一段。",
        foot="说明：为产业链结构描述，不指向具体企业。")

    columns(ax, [
        ("方案商", NAVY, "握标准和客户",
         "全球高速铜连接\n\n由安费诺、莫仕、\n\n泰科等主导。\n\n它们定义规格、\n\n绑定云厂商，\n\n既下订单，\n又是竞争者。",
         "位置", "定标准的那层，\n拿大头。"),
        ("线缆厂", RED, "赚良率与设备",
         "224G 平均\n\n3.56 元/米，\n\n成本 2.26 元。\n\n核心设备是\n\n发泡押出机，\n\n门槛高、\n周期长。",
         "处境", "高景气\n加低议价。"),
        ("材料设备", TEAL, "两头都在挤",
         "银、铜导体\n\n和胶料在涨，\n\n材料成本上行；\n\n7.7 亿元扩产，\n\n建设要 1—2 年，\n\n需求节奏却在变。",
         "风险", "扩产的时点\n决定生死。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三种视角")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
