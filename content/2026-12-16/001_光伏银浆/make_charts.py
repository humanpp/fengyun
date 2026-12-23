# -*- coding: utf-8 -*-
"""《银价涨到 3 万一公斤，光伏银浆成了组件第一大成本》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "成本表被重排",
        "银浆取代硅料，成了第一大成本",
        source="来源：三个皮匠报告 2026；行业成本结构测算。",
        punch="它的第一大成本，由跟光伏无关的市场定价。",
        foot="说明：占比随银价、硅价、组件版型变化，不同口径差异较大。")

    kpi_row(ax, [
        ("银浆占比", "3.4% → 22%+", "2023 → 2026", RED),
        ("硅料占比", "约 15% → 9.9%", "退居其后", NAVY),
        ("银价", "30,900 元/千克", "2026 年 1 月 SMM1 银", SLATE),
        ("年涨幅", "+147%", "2025 年 7,440 起", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么银浆涨得这么狠", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("定价", "银浆价格 = 银价 + 加工费，银价是穿透项。"),
        ("传导", "银价涨多少，银浆价格几乎涨多少。"),
        ("背景", "白银既有工业需求，也有金融属性。"),
        ("处境", "第一大成本由金融市场定价，行业说了不算。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_成本表重排")


def fig2():
    fig, ax = page(
        "银价与加工费",
        "营收百亿，毛利率 7%",
        source="来源：三个皮匠报告 2026；公司公开数据。",
        punch="营收大、利润薄，量一收缩就转亏。",
        foot="说明：为某全球龙头光伏导电浆料业务口径，非全公司。")

    vbars(ax, [
        ("2025 销量\n（百吨）", 18.67, NAVY),
        ("2026H1 销量\n（百吨）", 6.36, RED),
        ("毛利率\n（%）", 7.19, TEAL),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=22.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "2025 年收入 144.22 亿元，毛利率 7.19%，2026H1 转亏", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "第一行与第二行为销量（百吨），第三行为毛利率（%）；不同量纲仅作同图对照。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_银价与加工费")


def fig3():
    fig, ax = page(
        "三条减银路线",
        "把贵金属换成贱金属",
        source="来源：先进院 2026 测算模型；三个皮匠报告。",
        punch="省下来的钱，要在良率上还一部分。",
        foot="说明：银耗为单瓦口径，不同路线与工艺差异较大。")

    columns(ax, [
        ("路线一", NAVY, "0BB + 细线化",
         "把栅线做细，\n取消主栅。\n\nTOPCon 在 0BB\n与细线化推动下，\n单瓦银耗向\n7—9 毫克收敛。\n\n不改材料体系。",
         "代价", "印刷难度\n与良率上升。"),
        ("路线二", RED, "银包铜",
         "铜粉做核，\n表面包一层银。\n\n银含量 30%—50% 时\n金属化成本\n降约 0.15 元/瓦。\n\nHJT 已普遍用\n约 43% 银含方案。",
         "难点", "铜会氧化，\n工艺窗口窄。"),
        ("路线三", TEAL, "纯铜浆",
         "完全去银，\n用铜导电。\n\n已有企业\n小批量出货。\n\n2026 年银包铜 +\n纯铜浆出货\n有望超百吨。",
         "门槛", "25 年可靠性\n还没走完。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三条减银路线")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
