# -*- coding: utf-8 -*-
"""《胶膜占组件成本一成，涨价的决定权在 EVA 粒子上》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "胶膜是什么",
        "一层会粘的薄膜",
        source="来源：行业技术资料 2026。",
        punch="核心指标不是透明，是耐老化。",
        foot="说明：POE 与 EPE 合计渗透率为行业机构口径。")

    kpi_row(ax, [
        ("占组件成本", "5.9%", "约 0.044 元/瓦", NAVY),
        ("树脂占成本", "75%—80%", "EVA / POE 粒子", RED),
        ("EVA 份额", "约 45%", "2020 年为 72.5%", SLATE),
        ("POE+EPE", "53.2%", "2025 年 41.6%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "胶膜干三件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("粘接", "把玻璃、电池片、背板粘成一个整体，要扛 25 年。"),
        ("绝缘", "防止电池片与边框、背板之间漏电。"),
        ("保护", "挡水汽与紫外，防止腐蚀与黄变。"),
        ("代价", "胶膜一降解，整块板就废了。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_胶膜是什么")


def fig2():
    fig, ax = page(
        "一趟过山车",
        "从 9,000 到 12,650 再回 9,550",
        source="来源：SMM 2026-06-26。",
        punch="胶膜是中间层，两头都不在自己手里。",
        foot="说明：光伏级 EVA 粒子价格，元/吨，均价口径。")

    vbars(ax, [
        ("年初\n（千元/吨）", 8.85, GRAY),
        ("3 月高点\n（千元/吨）", 12.65, RED),
        ("6 月低点\n（千元/吨）", 9.55, NAVY),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=14.0, label_size=8.2, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "振幅超过 50%，源头是组件排产与原油", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "3 月抢出口：组件排产 27.19GW → 36.46GW；5 月窗口关闭即回落。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_价格过山车")


def fig3():
    fig, ax = page(
        "成本的传导",
        "油价的传导",
        source="来源：SMM 2026；行业成本结构资料。",
        punch="新能源的辅材，仍然挂在原油上。",
        foot="说明：乙烯与醋酸乙烯合计约占光伏 EVA 生产成本 80%。")

    columns(ax, [
        ("成本", NAVY, "80%",
         "乙烯 + 醋酸乙烯\n合计约占\nEVA 生产成本。\n\n二者由\n原油价格决定。\n\n1—4 月地缘冲突\n推涨原油。",
         "含义", "粒子的成本\n是油价的传导。"),
        ("POE", RED, "国产化 < 30%",
         "进口 4 碳链\n3 月涨 75.1%。\n\n国产 4 碳链\n两个月涨 40%。\n\nα-烯烃与催化剂\n是卡点。",
         "现状", "国产放量后\n可能降价换份额。"),
        ("减薄", TEAL, "克重下探",
         "胶膜按平米卖，\n减薄就是降本。\n\n但薄了之后\n粘接与耐老化\n会变差。\n\n需求被进步消灭。",
         "悖论", "你越省，\n需求越少。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_成本的传导")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
