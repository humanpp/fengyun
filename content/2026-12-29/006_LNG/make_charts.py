# -*- coding: utf-8 -*-
"""《LNG一天涨11.8%到7730元，比去年贵了一倍多》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "液化天然气：一天与一年",
        source="来源：生意社、同花顺、行业报价（2026-12-28）。",
        punch="单日 +11.8%，同比 +133.11%。",
        foot="说明：不同机构报价口径不同，绝对值不可直接混用。")

    kpi_row(ax, [
        ("12-28 现货价", "7,730 元/吨", "单日 +11.8%", RED),
        ("近一周涨幅", "+24.72%", "近一月 +21.85%", RED),
        ("同比涨幅", "+133.11%", "去年同期约 3,300 元/吨", NAVY),
        ("国产 LNG 均价", "8,099 元/吨", "进口均价 7,989 元/吨", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么冬天涨得这么急：三件事撞在一起", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("冷空气", "自北向南降温，12 月 30 日—1 月 1 日还有新一股冷空气"),
        ("城燃补库", "取暖用气增加，城燃补库、调峰需求集中释放"),
        ("液厂减产", "检修、保供、原料气受限，液厂库存低位、挺价"),
        ("海气控量", "接收站优先保管道气，液态外销减少、控量惜售"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "价格跳涨",
        "液化天然气基准价（元/吨）",
        source="来源：生意社（2026-12-28）。",
        punch="三天，6,914 → 7,730。",
        foot="说明：为生意社基准价口径，实际成交价因区域、液厂不同。")

    vbars(ax, [
        ("12 月 25 日", 6914, SLATE),
        ("12 月 28 日", 7730, RED),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.220, gap=0.160,
        scale=8000.0, label_size=8.6, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "国产液厂九连涨，七大区域报价突破 8,000 元/吨",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "液厂库存低位、没有销售压力；城燃补库与冷空气支撑价格。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_价格跳涨")


def fig3():
    fig, ax = page(
        "三层账",
        "LNG 这条链：液厂、接收站、城燃与用户",
        source="来源：生意社、百川盈孚、行业报价（2026-12-28）。",
        punch="赚的是「有气的人」，扛的是「要用气的人」。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("液厂", NAVY, "低库存挺价",
         "国产液厂\n检修、保供、\n原料气受限；\n库存低位；\n九连涨、\n单次涨\n200—350\n元/吨；\n国产均价\n约 8,099\n元/吨。",
         "状态", "有气就赚"),
        ("接收站", RED, "控量惜售",
         "进口 LNG\n平均出货价\n约 7,989\n元/吨；\n降温优先保\n管道气外输，\n液态外销\n减少；\n海气涨价\n100—200\n元/吨。",
         "状态", "保供优先"),
        ("城燃/用户", TEAL, "两头受挤",
         "城燃保居民\n供暖、居\n民气价受\n管制；\n工业用户\n气价上行；\n玻璃、陶瓷、\n化工成本\n跟着涨；\n部分用户\n改煤改电。",
         "状态", "成本承压"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
