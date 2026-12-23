# -*- coding: utf-8 -*-
"""《铝塑膜国产化率 30%，软包电池最贵的一层膜还在日韩手里》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "最难的一段还没国产",
        "2026 年铝塑膜的四个数",
        source="来源：三个皮匠报告（2026）、公开行业资料。",
        punch="产能不稀缺，稀缺的是进入验证名单的那张纸。",
        foot="说明：国产化率与自给率为不同口径，文中已分别标注。")

    kpi_row(ax, [
        ("国产化率", "30%—40%", "2014 年不足 10%", RED),
        ("日韩份额", "70%—80%", "高端由日本企业主导", NAVY),
        ("原材料占比", "约 70%", "其中铝箔超 50%", TEAL),
        ("铝价", "23,630 元/吨", "2026 年 7 月 +15.21%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么这层膜难做", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("结构", "外层尼龙、中间铝箔、内层热封层，三层复合"),
        ("三个不能", "不能漏、不能破、不能松：冲壳、封口都考工艺"),
        ("认证", "动力与储能客户对一致性容忍度极低，换膜要重调"),
        ("格局", "2025 年中国企业全球占比 42%，国内自给率约 60%"),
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
        "软包电池的产能与出货",
        "7 成利用率，拼的是结构",
        source="来源：三个皮匠报告《软包锂离子电池行业现状 2026》。",
        punch="不是抢产能，是去库存、提结构。",
        foot="说明：有效产能与出货为 2026 年预测口径，储能需求为其中一项。")

    vbars(ax, [
        ("有效产能\n（吉瓦时）", 720, SLATE),
        ("2026E 出货\n（吉瓦时）", 185, NAVY),
        ("储能需求\n（吉瓦时）", 68, RED),
    ], x0=0.115, base_y=0.385, max_h=0.275, width=0.135, gap=0.110,
        scale=800.0, label_size=7.8, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "全球软包有效产能 720 吉瓦时，产能利用率约 71%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位均为吉瓦时；出货为窄口径预测，柱高按 800 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_软包需求")


def fig3():
    fig, ax = page(
        "三类角色",
        "谁在等这张名单",
        source="来源：公开资料整理。",
        punch="一个材料的地位，取决于它被什么路线需要。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("膜厂", NAVY, "抢高端验证",
         "新纶新材超\n\n1 亿平，已用于\n半固态批量。\n\n紫江 5,100 万平，\n\n道明 5,000 万平。\n\n规划还有 2 亿平、\n1.2 亿平在路上。",
         "关键", "产能不缺，\n名单稀缺。"),
        ("电芯厂", RED, "等固态路线",
         "半固态 2026\n\n陆续装车。\n\n全固态 2027\n\n小规模量产。\n\n固态只能叠片，\n\n软包是天然载体，\n但对膜更挑。",
         "变化", "软包从\n边缘回到中心。"),
        ("设备厂", TEAL, "叠片要提速",
         "叠片空间利用率\n\n高 5%—10%，\n但速度慢。\n\nZ 字叠片\n\n约 0.45—0.8 秒/片，\n\n还容易吸多片、\n隔膜张力不均。",
         "机会", "软包扩产，\n设备先行。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三种角色")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
