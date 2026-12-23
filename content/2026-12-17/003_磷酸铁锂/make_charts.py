# -*- coding: utf-8 -*-
"""《磷酸铁锂涨到 6 万一吨，四代产品还缺 40 万吨》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "同一个行业，两个世界",
        "高端缺货，低端过剩",
        source="来源：中国能源报（2026-07-27）、电池工业网（2026）。",
        punch="行业利用率 75%，头部 96%，中小厂不到 50%。",
        foot="说明：产能利用率为企业与机构口径，统计范围不同会有差异。")

    kpi_row(ax, [
        ("动力型价格", "6.0 万元/吨", "一年前 3.5 万", RED),
        ("四代缺口", "34—49 万吨", "需求约 169 万吨", NAVY),
        ("头部开工", "95.92%", "上半年，满产满销", TEAL),
        ("行业开工", "75%", "7 月均值约 90%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "四代及以上，为什么补不上", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("需求", "2026 年四代及以上高压实需求约 169 万吨"),
        ("供给", "能稳定量产的 120 万—135 万吨，占需求八成"),
        ("排期", "头部企业订单已排到 2027 年上半年"),
        ("分化", "二代收缩、三代主流、五代下半年批量"),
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
        "非锂成本",
        "涨的不是锂，是硫和磷",
        source="来源：电池工业网（2026）；报价为 2026 年主流区间中值。",
        punch="非锂成本一年涨了 5,000 元/吨，顶上一个加工费的一半。",
        foot="说明：取区间中值示意，含税与否各口径不同。")

    vbars(ax, [
        ("磷酸一铵\n（元/吨）", 3850, TEAL),
        ("湿法磷酸\n（元/吨）", 7750, NAVY),
        ("磷酸铁\n（元/吨）", 15500, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.135, gap=0.105,
        scale=17000.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "磷酸一铵 3,700—4,000｜湿法磷酸 7,000—8,500｜磷酸铁最高 1.55 万", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条均为 2026 年主流报价区间中值，单位元/吨；柱高按 17,000 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_成本从哪来")


def fig3():
    fig, ax = page(
        "三种厂，三种活法",
        "差别不在产线，在有没有一体化和配方",
        source="来源：公开数据整理。",
        punch="涨价的是产品，赚钱的是能做四代的那几条线。",
        foot="说明：为一般性描述，不指向具体企业。")

    columns(ax, [
        ("头部企业", NAVY, "满产满销",
         "上半年开工\n95.92%。\n\n六成以上出货\n是高端产品。\n\n毛利率从\n8.89% 提到 14.81%。\n\n交付周期 7 天。",
         "底气", "有磷矿，\n有一体化。"),
        ("中小厂", RED, "开工不到一半",
         "开工率普遍\n不足 50%。\n\n缺高端产能，\n又没成本优势。\n\n订单流失后\n只能减产停产。",
         "处境", "开了就亏，\n不开也亏。"),
        ("上下游", TEAL, "改计价条款",
         "过去是碳酸锂\n联动加加工费。\n\n现在要改\n磷酸铁联动。\n\n风险要一起\n担，不再独扛。",
         "信号", "利润分配\n要重新切。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三种厂")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
