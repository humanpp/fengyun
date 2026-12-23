# -*- coding: utf-8 -*-
"""《锡价 36 万一吨，缅甸矿只恢复一半，焊锡厂不敢囤货》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "锡的四个数",
        "2026 年的供给与价格",
        source="来源：上海有色网 SMM、华泰期货锡月报（2026-11-01）。",
        punch="矿只开了一半，价格就跌不到成本线。",
        foot="说明：价格为期货主力口径，开工与加工费为机构调研值。")

    kpi_row(ax, [
        ("价格中枢", "36万元", "沪锡 36—39 万区间震荡", RED),
        ("佤邦复产", "40%-50%", "全面复产推迟到 2027 年", NAVY),
        ("云南加工费", "17500元", "9 月末是 18,000 元/吨", TEAL),
        ("焊料开工率", "79.1%", "9 月，环比 +6.3 个点", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么锡价下不来也上不去", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("矿", "9 月自缅甸进口 5,506 吨，环比 −25.55%"),
        ("冶炼", "云南开工率自 91.32% 回落至 84.78%"),
        ("需求", "集成电路产量 +20.6%，手机出货 −19%"),
        ("结果", "三地显性库存低位，供给端托底、需求端压顶"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.152, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "沪锡价格",
        "一个月跌了 12%",
        source="来源：上海有色网 SMM（2026-11）。",
        punch="高位震荡，不是单边。",
        foot="说明：沪锡主力合约价格，单位万元/吨。")

    vbars(ax, [
        ("9 月末\n（万元/吨）", 40.96, SLATE),
        ("10 月 30 日\n（万元/吨）", 36.09, NAVY),
        ("11 月 3 日\n（万元/吨）", 35.18, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=44.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "机构判断：沪锡在 36 万至 39 万元/吨区间震荡", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条为沪锡主力收盘价，柱高按 44 归一；11 月 3 日为夜盘价。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_锡价")


def fig3():
    fig, ax = page(
        "三段供给",
        "谁最被动",
        source="来源：公开报道与行业资料整理。",
        punch="锡是工业味精，矿才是命门。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("矿端", NAVY, "命门",
         "佤邦复产\n\n仅 40%—50%。\n\n全面复产\n推迟到 2027。\n\n印尼出口\n\n1—8 月 −18%。\n\n新项目都在\n2028 年以后。",
         "供给", "矿少，后面的\n全都要等。"),
        ("冶炼", RED, "吃不饱",
         "云南加工费\n\n落到 17,500。\n\n广西江西湖南\n60% 矿 13,500。\n\n江西开工率\n\n只有 32%。\n\n加工费是\n历史低位。",
         "处境", "抢矿比\n抢订单更难。"),
        ("焊料", TEAL, "用料的人",
         "9 月开工率\n\n79.1%。\n\nAI 与汽车\n高端焊料有韧性。\n\n消费电子、\n\n光伏焊带偏弱。\n\n高价不敢囤货。",
         "应对", "按需采购，\n不赌库存。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三段供给")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
