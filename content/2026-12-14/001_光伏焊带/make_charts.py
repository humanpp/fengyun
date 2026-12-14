# -*- coding: utf-8 -*-
"""《铜价涨到十万，一块光伏板的焊带成本多出半个点》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "一块板的成本表",
        "焊带排第四，却是最先被动的那一项",
        source="来源：网易号《铜价高组件怎么降本》2026-10；头豹研究院 2026。",
        punch="前四项里，只有焊带能靠换材料立刻省。",
        foot="说明：按 TOPCon 210R 双玻组件全成本 0.745 元/瓦拆解。")

    hbars(ax, [
        ("银浆 0.113 元/瓦", 15.2, NAVY),
        ("玻璃 0.097 元/瓦", 13.0, TEAL),
        ("铝边框 0.092 元/瓦", 12.3, SLATE),
        ("焊带 0.046 元/瓦", 6.2, RED),
    ], x_right=0.760, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{}%", label_size=8.4, value_size=9.4, scale=90.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.418, "铜在焊带材料成本里占 85%，锡占 15%", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "锡的单价是铜的四倍，所以锡在成本里的占比高于它的用量占比。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "组件单瓦净利 −0.014 元，任何一分钱的辅材涨价都不是“少赚”。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图1_一块板的成本表")


def fig2():
    fig, ax = page(
        "一万块，半个点",
        "铜价每涨 1 万元/吨，焊带占比升 0.5 个百分点",
        source="来源：行业换算口径 2026；沪铜盘面数据。",
        punch="6.2% 到 7%—8%，只用了铜价从八万到十万这一段。",
        foot="说明：占比随组件版型、硅料与铜价变化，非固定值。")

    kpi_row(ax, [
        ("沪铜高点", "108,390", "元/吨（2026-10-27）", RED),
        ("焊带占比", "6.2%", "铜价八万时", GRAY),
        ("铜价十万", "7%—8%", "升约 1—1.8 个点", NAVY),
        ("单块多花", "约 5 元", "600 瓦组件口径", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "这笔账怎么算", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("材料", "铜 85%、锡 15%，合计占焊带成本九成以上。"),
        ("定价", "成本加成：铜价 + 锡价 + 加工费，涨的是代收代付。"),
        ("利润", "互连焊带毛利只有 4%—5%，涨价不落在自己账上。"),
        ("替代", "铜铝复合：轻一半，铜用量大幅下降，BC 已批量用。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_铜价与占比")


def fig3():
    fig, ax = page(
        "两头受挤",
        "上游集中，下游更集中",
        source="来源：行业公开资料 2026。",
        punch="中间这一段，永远是最难受的。",
        foot="说明：描述的是议价结构，不代表具体企业经营情况。")

    columns(ax, [
        ("上游", NAVY, "铜杆铜带",
         "无氧铜杆供应\n格局集中。\n\n头部铜加工企业\n议价能力增强。\n\n铜价波动\n直接传导。",
         "赚什么", "加工费 +\n铜价波动的钱。"),
        ("中间", RED, "焊带制造",
         "材料占九成。\n\n毛利率 12%—20%，\n互连焊带只有 4%—5%。\n\n涨价的每一分钱\n都不属于自己。",
         "处境", "营收大、\n利润薄。"),
        ("下游", TEAL, "组件厂",
         "集中度更高。\n\n单瓦净利为负，\n压价能力强。\n\n降本顺序里，\n辅材排前面。",
         "动作", "换材料、\n压加工费。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_两头受挤")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
