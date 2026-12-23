# -*- coding: utf-8 -*-
"""《取向硅钢跌了 22%，高磁感的反而涨了 10%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "总量往下，高端往上",
        "2026 年取向硅钢的两个方向",
        source="来源：Mysteel（2026-09、2026-11）。",
        punch="平均跌 22%，高端涨 8% 到 10%。",
        foot="说明：均价为全年同比口径，牌号不同价格差异很大。")

    kpi_row(ax, [
        ("全年均价", "11,723 元/吨", "同比 −22.35%", RED),
        ("高磁感增量", "+27.48%", "上半年同比", TEAL),
        ("普通取向", "−20.14%", "同期在退", SLATE),
        ("高端涨价", "+8% 到 10%", "上半年牌号", NAVY),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么同一个市场两个方向", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("供给", "1—10 月取向产量同比 +11.74%，库存处近年高位"),
        ("普料", "家电内需弱、工业电机刚需，价格弱稳磨底"),
        ("高端", "特高压与变压器出口拉动，铁损要求卡死低牌号"),
        ("结构", "增量几乎全在高磁感，普通取向在减产转线"),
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
        "高端产能也在往高端走",
        "宝钢取向总产能 120 万吨到 164 万吨",
        source="来源：Mysteel（2026-09）。",
        punch="扩的不是低端，是把低端换成高端。",
        foot="说明：为宝钢取向硅钢产能口径，含在建两座高端工厂 44 万吨。")

    vbars(ax, [
        ("投产前\n（万吨）", 120, SLATE),
        ("新增\n（万吨）", 44, TEAL),
        ("投产后\n（万吨）", 164, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=180.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "高端取向产能占国内超 60%，特高压用取向市占约 60%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位万吨：投产前 120、新增 44、投产后 164；柱高按 180 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_产能")


def fig3():
    fig, ax = page(
        "三类买家",
        "谁在为高端付钱",
        source="来源：公开数据整理（2026）。",
        punch="风险不在需求，在出口通道。",
        foot="说明：为一般性描述，不代表具体订单。")

    columns(ax, [
        ("电网", NAVY, "必须用高端",
         "十五五电网\n\n投资约 4 万亿元，\n同比增 40%。\n\n南网近 1 万亿元。\n\n15 项特高压\n直流工程推进。",
         "门槛", "铁损要求卡死\n低端牌号。"),
        ("出口", RED, "外部一道门",
         "变压器出口\n903.74 亿美元，\n\n同比 +34.89%。\n\n但欧盟 3 月\n\n发起保障措施\n调查，通道有变。",
         "风险", "将近 15 万吨\n对欧出口待定。"),
        ("机器人", TEAL, "新增的小单",
         "人形机器人\n\n全年预计破\n10 万台。\n\n每万台约耗\n百吨级高端钢。\n\n量小，但要超薄。",
         "意义", "新客户愿意\n为性能付钱。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三类买家")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
