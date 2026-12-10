# -*- coding: utf-8 -*-
"""《液冷订单排到 2027，净利率只有 5.2%》配套图表

事实口径：
  · 申菱前三季营收 34.33 亿 +36.91%，归母净利 1.42 亿 -5.38%；Q3 净利率 5.2%。
  · 存货 26.35 亿 + 应收 32.43 亿 ≈ 59 亿，为前三季营收 1.7 倍；经营现金流 -10.23 亿。
  · 价值分布：冷板 32%、快接头 28%、CDU 25%、管路 10%、冷却液 5%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "收入翻倍，利润倒退",
        "一家液冷企业前三季度的四个数",
        source="来源：申菱环境 2026 年三季报。",
        punch="订单排到 2027 年，单季净利率只有 5.2%。",
        foot="说明：财务数据为公司披露口径，示例不代表全行业平均。")

    kpi_row(ax, [
        ("营收增速", "+36.91%", "34.33 亿元", RED),
        ("净利增速", "-5.38%", "1.42 亿元", TEAL),
        ("单季净利率", "5.2%", "三季度 0.88 亿元", NAVY),
        ("毛利率", "19.49%", "同比 -1.12 个点", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "钱压在三个地方", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("存货", "26.35 亿元，是等着装配的泵、阀、换热器与管路。"),
        ("应收", "32.43 亿元，设备要安装、调试、验收才确认收入。"),
        ("两项合计", "约 59 亿元，相当于前三季度营收的 1.7 倍。"),
        ("现金流", "经营净额 -10.23 亿元，去年同期仅 -477 万元。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图1_收入与利润")


def fig2():
    fig, ax = page(
        "钱在哪一段",
        "液冷系统价值分布（%）",
        source="来源：制冷快报行业分析 2026-12。",
        punch="越靠近芯片越值钱：二次侧吃下七成到七成半的价值。",
        foot="说明：价值分布为行业通行口径，不同方案差异较大。")

    hbars(ax, [
        ("冷板", 32, RED),
        ("快接头", 28, NAVY),
        ("CDU 冷量分配", 25, TEAL),
        ("管路", 10, SLATE),
        ("冷却液", 5, GRAY),
    ], x_right=0.800, y_top=0.770, step=0.062, bar_h=0.050,
        value_fmt="{}%", label_size=8.6, value_size=9.4, scale=32.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "两段的毛利率差一倍", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("上游零部件", "毛利率普遍 40%—60%，技术门槛在工艺与认证。"),
        ("中游集成", "毛利率大多 22%—30%，拼的是交付与垫资能力。"),
        ("所以都在往二次侧挤", "一次侧只占 25%—30%，二次侧占 70%—75%。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_钱在哪一段")


def fig3():
    fig, ax = page(
        "先垫钱，后收钱",
        "液冷设备的四步资金流",
        source="来源：行业公开资料与公司披露，2026-12。",
        punch="现款买零件，账期收货款，中间的缺口靠融资填。",
        foot="说明：付款条件因客户与项目而异，此处为典型情形。")

    flow(ax, [
        ("现款买零件", "泵阀、冷板\n大多现款", RED),
        ("垫资生产", "存货 26 亿\n压在仓库", NAVY),
        ("安装调试", "现场验收\n周期很长", SLATE),
        ("账期回款", "应收 32 亿\n才慢慢回来", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "三个问题，比订单更能说明问题", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("预付款比例", "预付款高，说明买方真急；全靠卖方垫资，是转嫁风险。"),
        ("应收周转天数", "天数在拉长，说明钱回来的速度在变慢。"),
        ("经营现金流", "利润可以修饰，现金流不行——钱没到账就是没到账。"),
        ("一句话", "订单是收入的前瞻，现金流是生存的底线。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_三个信号")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
