# -*- coding: utf-8 -*-
"""《铝箔加工费涨了 1500 元一吨，钠电池还要多用一倍》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "双铝箔",
        "钠电正负极都用铝",
        source="来源：上海有色网 2026；行业资料。",
        punch="钠不与铝合金化，锂会。",
        foot="说明：单 GWh 用量为行业测算口径，随电芯设计差异较大。")

    kpi_row(ax, [
        ("锂电单 GWh", "300—400 吨", "正极铝箔 + 负极铜箔", NAVY),
        ("钠电单 GWh", "800—1,000 吨", "正负极都用铝箔", RED),
        ("铜箔价格", "约 12 万元/吨", "对比铝约 4 万元/吨", SLATE),
        ("钠电占比", "翻倍", "单位用量", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么钠电要用双铝箔", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("锂电", "锂在低电位下与铝剧烈反应，负极只能用铜箔。"),
        ("钠电", "钠不与铝发生电化学合金化，负极也能用铝。"),
        ("成本", "铝约 4 万/吨，铜约 12 万/吨，省掉一层铜。"),
        ("意义", "钠电正极、负极、电解液还在争，铝箔没有分歧。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_双铝箔")


def fig2():
    fig, ax = page(
        "加工费在涨",
        "涨的是加工费，不是铝价",
        source="来源：SMM 2026；三个皮匠报告 2026。",
        punch="铝价是穿透项，加工费才是利润。",
        foot="说明：加工费为行业报价口径，不同规格与客户差异较大。")

    vbars(ax, [
        ("普通光箔 12μm\n（万元/吨）", 1.60, NAVY),
        ("13 / 15μm\n（万元/吨）", 1.45, SLATE),
        ("涂碳箔 12μm\n（万元/吨）", 2.40, RED),
    ], x0=0.080, base_y=0.385, max_h=0.275, width=0.100, gap=0.070,
        scale=3.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "涂碳箔加工费比普通光箔高近 55%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "12μm 累计涨 1,500 元/吨；铝箔仅占动力电池成本约 1%，客户对涨价不敏感。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_加工费")


def fig3():
    fig, ax = page(
        "85% 是一条线",
        "过了这条线，价格才有弹性",
        source="来源：中信建投测算 2026；三个皮匠报告。",
        punch="不是短缺就涨，是在“有效偏紧”和“广义宽松”之间找平衡。",
        foot="说明：产能利用率为有效产能口径，广义含闲置与可转产产能。")

    columns(ax, [
        ("供需", NAVY, "85%—86%",
         "2026 年\n需求 98—100 万吨。\n\n有效产能\n116 万吨，+21%。\n\n利用率\n85%—86%。",
         "含义", "进入\n真正的紧张区。"),
        ("2027", RED, "87%—92%",
         "需求 122—130 万吨，\n增速约 25%。\n\n有效产能\n141 万吨。\n\n三季度四季度\n新增有限。",
         "含义", "紧平衡\n还会延续。"),
        ("约束", TEAL, "117.4 万吨",
         "广义产能：\n把闲置轧机、\n可转产的包装箔\n都算上。\n\n二十多万吨\n“预备队”。",
         "作用", "加工费上行的\n实质性约束。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_供需与产能利用率")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
