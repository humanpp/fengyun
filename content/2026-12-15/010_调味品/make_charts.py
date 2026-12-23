# -*- coding: utf-8 -*-
"""《大豆涨 25%、瓶子涨 40%，酱油为什么不敢提价》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "一瓶酱油的成本",
        "包材比大豆还高",
        source="来源：三个皮匠报告 2026；中信证券 2026-12-14。",
        punch="成本涨两个点，利润就少一截。",
        foot="说明：直接材料占总成本约 80%，占比为行业通用口径。")

    hbars(ax, [
        ("塑料瓶 + 玻璃瓶", 23, NAVY),
        ("大豆和豆粕", 18, RED),
        ("白砂糖", 17, TEAL),
        ("小麦盐味精", 14, SLATE),
    ], x_right=0.760, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{}%", label_size=8.2, value_size=9.2, scale=30.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.418, "PET 涨 10% → 毛利率 −0.6 个百分点", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "大豆涨 10% → −1.1 个百分点；两项同时上行，毛利被压两个点以上。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "而龙头企业的毛利率，也只有 37%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图1_一瓶酱油的成本")


def fig2():
    fig, ax = page(
        "采购逻辑变了",
        "从千万家小店，到少数大厂",
        source="来源：公司报道与行业分析 2026。",
        punch="当客户集中，定价权就被收走。",
        foot="说明：B 端在复合调味料中占比已达 62.3%。")

    columns(ax, [
        ("过去", NAVY, "海量小店",
         "千万家中小\n餐饮门店\n自主采购。\n\n分散、稳定，\n造就渠道红利。\n\n经销商愿意\n提前打款囤货。",
         "结果", "渠道就是\n护城河。"),
        ("现在", RED, "少数大厂",
         "门店直接采购\n预制菜成品，\n不再自行动手调味。\n\n预制菜大厂\n议价能力极强，\n持续向上游压价。",
         "结果", "从分散客户\n变成强势客户。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.440)

    save(fig, "图2_采购逻辑的变化")


def fig3():
    fig, ax = page(
        "成本的传导",
        "三家一起扛",
        source="来源：中信证券 2026；公司公告。",
        punch="需求弱，就只能自己扛。",
        foot="说明：提价历史复盘为中信证券对五轮提价的统计。")

    kpi_row(ax, [
        ("餐饮社零", "+0.7%", "2026 年 10 月同比", GRAY),
        ("累计社零", "+2.2%", "1—10 月", SLATE),
        ("合同负债", "−76.3%", "较 2025 年末", RED),
        ("毛利率", "37.3%", "三季度，环比 −2.5pct", NAVY),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "提价的三个规律", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("性质", "成本上涨下的被动对冲，难以独立驱动增长。"),
        ("节奏", "小步、温和、多轮推进，单次中低个位数。"),
        ("分配", "消费者、经销商、企业三家一起扛。"),
        ("结果", "成本上行期，也是行业集中度的提升期。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_成本的传导")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
