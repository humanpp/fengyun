# -*- coding: utf-8 -*-
"""《负极掺 5% 的硅，续航多一成，车厂却不敢多加》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "两个理论值",
        "石墨走到顶了，硅还有十倍空间",
        source="来源：今日头条《硅碳负极「万吨级」跃迁背后的现实博弈》2026。",
        punch="方向毫无疑问，问题是掺多少。",
        foot="说明：毫安时/克为比容量单位。")

    vbars(ax, [
        ("石墨（理论上限）", 372, GRAY),
        ("高端人造石墨（实测）", 365, NAVY),
        ("硅（理论）", 4200, RED),
    ], x0=0.160, base_y=0.385, max_h=0.275, width=0.150, gap=0.110,
        scale=4200.0, label_size=8.4, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "为什么必须往硅走", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "商用高端人造石墨已做到理论值的 97% 以上，提升空间接近极限；而下游对能量密度的需求还在涨。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图1_两个理论值")


def fig2():
    fig, ax = page(
        "掺多少，是一条算出来的线",
        "硅含量与三项指标的取舍",
        source="来源：今日头条 2026；三个皮匠报告《硅碳负极材料行业分析》2026。",
        punch="多掺两个点，首效和膨胀同时失守。",
        foot="说明：硅含量指单体电芯的硅含量，非负极材料本身的掺硅比例。")

    columns(ax, [
        ("5%—8%（动力主流）", TEAL, "稳妥区间",
         "能量密度提升\n约一成。\n\n循环可做到\n800 次左右。\n\n首效与膨胀\n都在可接受范围。",
         "适合", "追求 1000 次\n以上循环的车。"),
        ("超过 10%", RED, "不可接受",
         "首次库伦效率\n掉到 82% 以下。\n\n循环 500 周\n膨胀率超过 25%。\n\n两项同时失守。",
         "代价", "动力电池的\n长循环要求过不去。"),
        ("半固态 / 全固态", NAVY, "空间打开",
         "半固态可提到\n15%—20%。\n\n全固态目标\n20% 以上。\n\n靠刚性骨架\n约束硅的膨胀。",
         "关键", "硅碳的渗透率，\n跟固态进度绑着。"),
    ], y=0.205, h=0.490, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_掺多少")


def fig3():
    fig, ax = page(
        "三道关，都在钱上",
        "性能、价格、验证周期",
        source="来源：三个皮匠报告 2026；GGII 与高工锂电数据。",
        punch="手机上能用，不代表车上敢用。",
        foot="说明：平衡点按容量价格折算，不同规格差异较大。")

    kpi_row(ax, [
        ("当前价格", "40—75", "万元/吨", RED),
        ("中端平衡点", "11—15", "万元/吨", NAVY),
        ("高端动力平衡点", "15—17", "万元/吨", SLATE),
        ("2026 渗透率", "18%+", "出货占比 12.1% 起", TEAL),
    ], x0=0.050, y=0.640, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.290, LIGHT, face="white")
    ax.text(0.068, 0.562, "手机上早就用上了", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.544, 0.544], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("手机", "2024 年下半年起批量搭载，高端机渗透率 18.2% 升至 26.7%，有企业做到 25% 掺硅。"),
        ("车", "只敢用 5%—8%：循环要 1000 次以上，验证以年计。"),
        ("成本大头", "多孔碳占硅碳负极总成本 40%—80%。"),
        ("工艺", "气相沉积把反应从数小时压到秒级，但流化床设备 2025 年才完成商业交付验证。"),
    ]
    y = 0.512
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.6, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.048

    save(fig, "图3_成本三道关")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
