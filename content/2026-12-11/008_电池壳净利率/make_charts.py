# -*- coding: utf-8 -*-
"""《电池壳做得越多越不赚钱，净利率只有 4.6%》配套图表

事实口径：
  · 某结构件企业 2026 前三季营收 19.10 亿元（+59.8%），归母净利 0.87 亿元（+158.9%）。
  · 2026H1 结构件毛利率 15.25%（+3.58pt）；净利率约 4.6%（计算值）。
  · 2025 年中国锂电池结构件市场 611 亿元（+25.3%）。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, vbars, columns)


def fig1():
    fig, ax = page(
        "营收与净利",
        "一家电池结构件企业的四个数",
        source="来源：公司 2026 年三季报与中报，经平安证券研报 2026-12-02 引述。",
        punch="利润涨得比收入快，净利率还是只有 4.6%。",
        foot="说明：净利率为按披露数据计算所得，业务含非结构件板块。")

    kpi_row(ax, [
        ("前三季营收", "19.10 亿元", "同比 +59.8%", NAVY),
        ("归母净利", "0.87 亿元", "同比 +158.9%", RED),
        ("结构件毛利率", "15.25%", "较 2025 年 +3.58 个点", SLATE),
        ("净利率", "约 4.6%", "按营收与归母净利计算", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "这门生意到底卖什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("产品", "方形铝壳、圆柱钢壳、软包铝塑膜，加顶盖、极柱、防爆阀。"),
        ("作用", "装住电芯、密封、导热——三件事，都不产生性能溢价。"),
        ("市场", "2025 年中国锂电池结构件 611 亿元，同比 +25.3%。"),
        ("一句话", "量很大、增速不低，但它是「按件计价」的生意。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_营收与净利")


def fig2():
    fig, ax = page(
        "毛利与净利",
        "中间那 10 个点去哪了",
        source="来源：公司 2026 年中报与三季报，经平安证券研报 2026-12-02 引述。",
        punch="模具、开发、年降，三样都不随产量摊薄。",
        foot="说明：净利率为计算值，与结构件单项毛利率非同一口径。")

    vbars(ax, [
        ("结构件毛利率", 15.25, NAVY),
        ("公司净利率", 4.6, RED),
    ], x0=0.150, base_y=0.385, max_h=0.275, width=0.150, gap=0.120,
        scale=15.25, label_size=8.6, value_size=13.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "三样吃掉 10 个点", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "模具：每款电芯一套，厂里先出钱。开发：打样试模小批验证，陪客户跑完整流程。年降：采购协议里的年度降价条款。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_毛利与净利")


def fig3():
    fig, ax = page(
        "两本账",
        "方形与圆柱，两种生意",
        source="来源：公司披露与平安证券研报 2026；大圆柱电池发展白皮书 2026。",
        punch="成本不随产量摊薄，随「型号数量」膨胀。",
        foot="说明：占比为公司锂电池精密结构件收入内部结构。")

    columns(ax, [
        ("方形", NAVY, "单价高、型号多",
         "尺寸大、结构复杂\n要防爆阀与极柱\n单位价值量更高\n但每款电芯\n都要重开一套模具",
         "拼的是开发效率", "型号越多\n成本越高"),
        ("圆柱", TEAL, "单价低、可复用",
         "2170、4680 等\n行业通用尺寸\n模具可以复用\n规模效应明显\n但单价更低",
         "拼的是规模", "出货越多\n单价越低"),
        ("新变量", RED, "全极耳",
         "焊点比 2170 多五倍\n焊接设备多三倍\n脉冲激光换连续激光\n容错空间被压窄",
         "门槛抬了一档", "价格战好打一点\n但设备投入也上去了"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_两本账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
