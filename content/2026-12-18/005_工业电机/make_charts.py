# -*- coding: utf-8 -*-
"""《IE4 成了新装机主流，还有 2.83 亿千瓦老电机没换》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "标准一抬，结构就变",
        "2026 年工业电机的四个数",
        source="来源：三个皮匠报告（2026）、中国工控网（2026-08）。",
        punch="工业用电的四分之三，从电机线圈里流过去。",
        foot="说明：渗透率为新增工业电机口径，保有量为全国口径。")

    kpi_row(ax, [
        ("IE4+ 渗透率", "55%—60%", "2026 年一季度新增", RED),
        ("2025 年", "约 28%", "一年翻倍", NAVY),
        ("替换目标", "165 万台", "2026 年全国低效电机", TEAL),
        ("电机保有量", "32.7 亿千瓦", "年用电超 4.5 万亿度", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么换得动", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("标准", "能效强制标准把低效电机挡在市场外，不能产不能卖"),
        ("回本", "化工 IE4 改造单台年节电 2.4 万度，10 个月回本"),
        ("成本", "永磁电机中磁性材料超 30%、硅钢 20%、铜 15%"),
        ("格局", "卧龙 22.3% 居首，前五合计约 42%，提升 3 个点"),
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
        "高效电机占比",
        "三年从 39% 到 73%",
        source="来源：三个皮匠报告《电机市场 2026 分析》。",
        punch="产量在降，利润在涨，结构才是那件事。",
        foot="说明：前两根为高效节能电机产量占比，第三根为 IE4+ 新增渗透率。")

    vbars(ax, [
        ("三年前\n（%）", 39, SLATE),
        ("现在\n（%）", 73, NAVY),
        ("2026Q1 新增\n（%）", 57.5, RED),
    ], x0=0.115, base_y=0.385, max_h=0.275, width=0.135, gap=0.110,
        scale=80.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "同期交流电动机产量四年少了 5,513 万千瓦，行业利润却涨 22.8%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位 %，口径分别为产量占比与新增渗透率，柱高按 80 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_渗透率")


def fig3():
    fig, ax = page(
        "三种角色",
        "谁被标准推着走",
        source="来源：公开资料整理。",
        punch="真正的开关，是工厂那个“停下来换”的决定。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("电机厂", NAVY, "标准就是入场券",
         "IE4 已是\n\n基准配置，\n\nIE5 才是溢价。\n\n头部靠稀土\n\n垂直整合，\n\n有 15%—20%\n\n成本优势。",
         "关键", "低效产能退出，\n份额往头部走。"),
        ("用电机厂", RED, "算电费，不算情怀",
         "满负荷运行，\n\n10 个月回本。\n\n一天一班，\n\n回本拉长到\n4.6 年。\n\n换还要停线，\n\n停一天也是钱。",
         "前提", "谁掏钱，\n停不停线。"),
        ("磁材与硅钢", TEAL, "成本的上游",
         "磁性材料占\n\n电机成本 30%+，\n\n硅钢占 20%。\n\n硅钢从 0.93 万\n\n降到 0.71 万，\n\n稀土仍在高位。",
         "影响", "稀土一涨，\n回本变长。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三种角色")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
