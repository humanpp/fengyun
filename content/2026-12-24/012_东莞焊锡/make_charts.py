# -*- coding: utf-8 -*-
"""《锡和银占了一半采购，东莞这家焊锡厂的毛利只剩19%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "四个数",
        "一家电子材料厂的成本表",
        source="来源：优邦科技招股书（转引自观点网，2026-12-23）。",
        punch="锡和银占采购 52%，最走量的焊锡料毛利 19%。",
        foot="说明：为 2025 年招股书口径。")

    kpi_row(ax, [
        ("锡锭采购占比", "38.36%", "2025 年，2.92 亿元", NAVY),
        ("银采购占比", "14.28%", "2025 年，1.09 亿元", TEAL),
        ("焊锡材料毛利率", "19.23%", "2025 年", RED),
        ("电子胶毛利率", "37.22%", "2025 年，三年降 5.19pct", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "两种金属，两条业务线", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("焊锡材料", "锡膏、锡条、锡丝：靠锡；收入占比升至 51.32%"),
        ("电子胶", "导电胶、粘接胶：靠银；毛利率 37.22%，占比在降"),
        ("湿化学品", "毛利率由 37.74% 降至 28.12%，大客户改材质拖累"),
        ("金属涨价", "2025 年锡均价 23.84 万元/吨（+7.81%）、银 807.94 万元/吨（+25.80%）"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.160, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "毛利率",
        "2025 年三大业务毛利率（%）",
        source="来源：优邦科技招股书（转引自观点网，2026-12-23）。",
        punch="卖得最多的，毛利最低。",
        foot="说明：为招股书披露口径；湿化学品 2023 年为 37.74%。")

    hbars(ax, [
        ("电子焊接材料", 19.23, RED),
        ("湿化学品", 28.12, TEAL),
        ("电子胶粘剂", 37.22, NAVY),
        ("电子胶粘剂 2023", 42.41, SLATE),
    ], x_right=0.860, y_top=0.740, step=0.076, bar_h=0.058,
        scale=48, value_fmt="{}%", label_size=8.2, value_size=8.6)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.417, "两年套保，只覆盖三分之一的涨价", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    rows = [
        ("比例", "锡锭套期保值 86.63%、银 90.42%"),
        ("效果", "全年套保浮盈 898.23 万元，覆盖约三分之一成本增量"),
        ("客户", "前五大客户占主营收入 45.07%，三年降近 9 个百分点"),
    ]
    y = 0.372
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.6, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.130, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.036

    save(fig, "图2_毛利率")


def fig3():
    fig, ax = page(
        "三层账",
        "谁在定价，谁在扛",
        source="来源：优邦科技招股书、生意社（2026-12-23/24）。",
        punch="电子材料厂的利润，夹在锡价与客户之间。",
        foot="说明：为产业链描述，不指向具体企业。")

    columns(ax, [
        ("金属端", NAVY, "涨价",
         "2025 年锡均价\n23.84 万元/吨\n（+7.81%）、银\n807.94 万元/吨\n（+25.80%）；\n2026 年 12 月锡\n约 33 万元/吨、\n银约 1,000 万元/\n吨。",
         "源头", "锡、银涨价，\n直接进成本表。"),
        ("材料厂", RED, "薄利",
         "2025 年营收 11.36\n亿元、净利 1.08\n亿元；焊锡毛利\n19.23%、电子胶\n37.22%；锡套保\n86.63%、银\n90.42%，只覆盖\n三分之一涨价。",
         "加工", "增收不一定\n增利。"),
        ("大客户", TEAL, "定标准",
         "前五大客户占主营\n45.07%；富士康\n由钛合金边框转铝\n合金，湿化学品毛\n利三年掉近 10 个\n百分点；客户结构\n决定产品线。",
         "议价", "客户一转身，\n产线跟着改。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
