# -*- coding: utf-8 -*-
"""《国内少卖 6.3 万辆，海外多卖 6.5 万辆》配套图表

事实口径（吉利 2026-12-01 快报及公开测算）：
  · 11 月总销量 31.22 万辆，出口 10.73 万辆，国内 20.49 万辆（-23.6%）。
  · 去年同期国内 26.83 万辆，出口约 4.21 万辆（按同比增量反推）。
  · 2026Q3 出口占销量 40%、贡献 92.9% 净利润。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "一年少卖 56 万辆",
        "吉利汽车：国内与出口（万辆）",
        source="来源：吉利汽车 2026-12-01 快报；公开测算。",
        punch="国内少 6.34 万，海外多 6.52 万。",
        foot="说明：国内为总销量减出口的估算值；去年出口按增量反推。")

    hbars(ax, [
        ("2025-11 国内", 26.83, GRAY),
        ("2026-11 国内", 20.49, RED),
        ("2025-11 出口", 4.21, GRAY),
        ("2026-11 出口", 10.73, NAVY),
    ], x_right=0.780, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{:.2f} 万", label_size=8.2, value_size=9.2, scale=26.83)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "前 11 个月看得更清楚", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("总销量", "285.8 万辆，比去年多 7 万辆。"),
        ("出口", "101.2 万辆，年度目标提前完成。"),
        ("国内", "184.6 万辆，去年同期 240.8 万辆，-23.3%。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_一进一出")


def fig2():
    fig, ax = page(
        "六成的车，七分之一的利润",
        "2026 年第三季度：销量与利润的来源",
        source="来源：公开财报数据，经媒体 2026-11 分析。",
        punch="国内在打价格战，海外还能按指导价卖。",
        foot="说明：季度口径，出口含整车与 CKD。")

    flow(ax, [
        ("国内销量", "占 60%\n约 48.5 万辆", GRAY),
        ("国内利润", "只贡献 7.1%\n价格战最狠", RED),
        ("出口销量", "占 40%\n约 32.3 万辆", NAVY),
        ("出口利润", "贡献 92.9%\n按指导价卖", TEAL),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "单车经营利润（全球合并口径）", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("比亚迪", "约 1465 欧元，唯一破千欧元的中国品牌。"),
        ("吉利", "约 800 欧元。"),
        ("上汽 MG", "约 625 欧元。"),
        ("奇瑞", "约 535 欧元。"),
        ("说明", "全球合并口径，欧洲还要叠加关税与渠道成本。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.175, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.036

    save(fig, "图2_利润在哪")


def fig3():
    fig, ax = page(
        "三条出海路，一条比一条重",
        "从卖车到造车",
        source="来源：企业公开信息；欧盟委员会公告。",
        punch="配额越紧，越要卖贵的车。",
        foot="说明：三条路径可并行，非互斥。")

    columns(ax, [
        ("整车出口", GRAY, "最轻",
         "· 国内造、海外卖\n"
         "· 见效最快\n"
         "· 受关税与配额约束\n"
         "· 欧盟最高 45.3%\n"
         "· 混动还有配额",
         "风险", "政策一变\n量就没了\n议价最弱"),
        ("本地建厂", NAVY, "最重",
         "· 福特西班牙合资\n"
         "· 雷诺巴西共享产能\n"
         "· 比亚迪匈牙利与法国\n"
         "· 投资几十亿\n"
         "· 三年才满产",
         "好处", "换本地身份\n绕开配额\n贴近市场"),
        ("收品牌", TEAL, "最快",
         "· 沃尔沃、路特斯\n"
         "· 极星、smart\n"
         "· 工厂渠道现成\n"
         "· 省去从零建网\n"
         "· 整合最难",
         "好处", "拿到现成网络\n也拿到\n整合的麻烦"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三种路径")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
