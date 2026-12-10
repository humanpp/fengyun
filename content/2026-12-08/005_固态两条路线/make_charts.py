# -*- coding: utf-8 -*-
"""《半固态装了 60 万辆，全固态还卡在良品率 70%》配套图表

事实口径：
  · 液态 160—300Wh/kg；半固态 300—500；全固态 400—900。
  · 2026 年半固态装车 60—70 万辆约 82GWh；2027 年全固态约 2.3GWh；2030 年 21.9GWh。
  · 全固态中试良率不足 70%，材料成本 2—5 元/Wh。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, vbars)


def fig1():
    fig, ax = page(
        "三条路线，三个量级",
        "单体能量密度上限（瓦时/公斤）",
        source="来源：证券时报 2026-12；行业研究汇总。",
        punch="液体含量从 20% 降到 5%，再从 5% 降到零——每一步都是台阶。",
        foot="说明：上限为企业披露或实验室口径，量产实测值通常更低。")

    hbars(ax, [
        ("液态电池", 300, GRAY),
        ("混合固液", 500, NAVY),
        ("全固态", 900, RED),
    ], x_right=0.810, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}", label_size=9.0, value_size=11.0, scale=900.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "分开看液体含量与耐温", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("液态", "电解液约占 20%，耐温上限约 55℃，漏液与起火风险仍在。"),
        ("混合固液", "液体 5%—10%，耐温上限约 80℃，安全性是减少不是消除。"),
        ("全固态", "几乎无液体，耐温 -40℃ 至 150℃，但固固界面是死结。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.160, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_三条路线")


def fig2():
    fig, ax = page(
        "装的量差二十多倍",
        "固态路线装机与出货（GWh）",
        source="来源：行业研究汇总 2026-12；《2026 中国固态电池行业发展蓝皮书》。",
        punch="2027 年的 2.3GWh，大概是 2.9 万辆车的量。",
        foot="说明：按每车 80 度电折算约 2.9 万辆。")

    hbars(ax, [
        ("半固态 2026 装车", 82.0, NAVY),
        ("全固态 2030 出货", 21.9, TEAL),
        ("全固态 2027 交付", 2.3, RED),
    ], x_right=0.800, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}", label_size=9.0, value_size=11.0, scale=82.0)

    kpi_row(ax, [
        ("2026 半固态", "82 GWh", "约 60—70 万辆", NAVY),
        ("2027 全固态", "2.3 GWh", "约 2.9 万辆", RED),
        ("半固态良品率", "95%", "液态电池 98% 以上", TEAL),
        ("全固态良品率", "不足 70%", "中试线口径", SLATE),
    ], x0=0.050, y=0.230, w_each=0.216, h=0.150, gap=0.024)

    save(fig, "图2_装车量差距")


def fig3():
    fig, ax = page(
        "全固态的三个卡点",
        "从界面到设备，一环扣一环",
        source="来源：行业公开技术资料汇总，2026-12。",
        punch="压力从 20 兆帕降到 5 兆帕，这一步看着小，其实是能不能装车的关键。",
        foot="说明：良率与成本为中试线口径，量产数据尚未公开。")

    columns(ax, [
        ("卡点一", RED, "固固界面",
         "· 固固接触只有二维\n"
         "· 实际接触点仅名义面积几个点\n"
         "· 内阻大、发热、寿命短\n"
         "· 靠加压强行贴合\n"
         "· 一汽已降到 5 兆帕",
         "难点", "压力降不下来\n电池就装不进车\n总不能配液压夹具"),
        ("卡点二", NAVY, "良品率",
         "· 中试良率不足 70%\n"
         "· 液态电池 98% 以上\n"
         "· 报废的三十个已花完材料\n"
         "· 工时与折旧收不回\n"
         "· 直接推高成本三到五倍",
         "难点", "良率靠数据\n一点一点爬\n没有捷径"),
        ("卡点三", TEAL, "成本与设备",
         "· 材料 2—5 元/瓦时\n"
         "· 硫化锂 130 万元/吨\n"
         "· LPSC 电解质 3400 元/千克\n"
         "· 干法电极设备刚小批量\n"
         "· 不能用现有注液线",
         "难点", "设备不到位\n产线就建不快\n这是硬约束"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_四个卡点")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
