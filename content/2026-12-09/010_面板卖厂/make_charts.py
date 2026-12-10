# -*- coding: utf-8 -*-
"""《面板厂把两座工厂卖给台积电，产能退出了》配套图表

事实口径：
  · 友达出售一座 7.5 代厂与一座 5 代厂给台积电，7.5 代约占全球 TV 面板出货 2%—3%。
  · Q4 电视品牌采购季减 7%—8%，显示器 -9.6%，笔电 -25%+。
  · 65 寸现金成本 2026 +4%、2027 +6.6%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "第一座工厂被卖掉了",
        "面板产能的退出与需求的退潮",
        source="来源：公司公告与财联社 2026-11；TrendForce 2026-12-07。",
        punch="涨价函可以反复发，工厂卖掉就没了。",
        foot="说明：7.5 代线占比为机构估算，随统计口径变化。")

    kpi_row(ax, [
        ("出售产线", "2 座", "7.5 代 + 5 代", RED),
        ("占全球出货", "2%—3%", "7.5 代电视面板", NAVY),
        ("预计退出", "2027 上半年", "TCL 科技判断", TEAL),
        ("65 寸均价", "173 美元", "12 月持平", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么卖，不继续撑着", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("折旧早完了", "2000 年代投产的线，折旧完毕还不赚钱，说明现金成本都覆盖不了。"),
        ("买方更急", "台积电要洁净室做先进封装，改造比新建快一半。"),
        ("同一资产", "在不同行业里值不同的钱——这就是产业转移的机制。"),
        ("所以", "不是认输，是资产配置的调整。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图1_产能退出")


def fig2():
    fig, ax = page(
        "需求在退，价格在磨",
        "四季度三大应用的面板采购变化",
        source="来源：TrendForce 2026-12-07；群智咨询 2026-12-08。",
        punch="笔电季减可能超过 25%——最弱的一个。",
        foot="说明：为季度环比口径，不同机构统计略有差异。")

    hbars(ax, [
        ("笔电面板", 25.0, RED),
        ("显示器面板", 9.6, NAVY),
        ("电视面板", 7.5, TEAL),
    ], x_right=0.800, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="-{}%", label_size=9.0, value_size=11.0, scale=25.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "三个尺寸的价格", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("65 寸", "均价 173 美元，12 月持平。"),
        ("55 寸", "均价 123 美元，12 月持平。"),
        ("32 寸", "均价 35 美元，12 月持平。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.124, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_需求季减")


def fig3():
    fig, ax = page(
        "两头挤",
        "成本在涨，需求在退",
        source="来源：财联社 2026-11-13；Omdia。",
        punch="不是需求好到能涨价，是成本涨到不涨就亏。",
        foot="说明：现金成本为特定产线与尺寸口径，不同企业差异较大。")

    flow(ax, [
        ("成本在涨", "基板、PCB\nDDIC、偏光片", RED),
        ("稼动率在降", "高世代 80%\n低世代不足 70%", NAVY),
        ("需求在退", "笔电季减\n超 25%", SLATE),
        ("价格在磨", "三大应用\n全面持平", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "为什么涨不上去", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("成本端", "65 寸现金成本 2026 年 +4%、2027 年再 +6.6%。"),
        ("供给端", "都在控产，但谁都怕「自己减了、别人不减」。"),
        ("需求端", "品牌库存偏高，采购策略谨慎，拉货意愿弱。"),
        ("结果", "寡头博弈：合作双赢，但每个人都有背叛的动机。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.146, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_两头挤")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
