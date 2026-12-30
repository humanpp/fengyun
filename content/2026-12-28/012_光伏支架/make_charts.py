# -*- coding: utf-8 -*-
"""《光伏装机少了48%，支架用的锌铝镁价差跌到750元》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "光伏支架：装机降、产量没降、价差被压",
        source="来源：Mysteel（2026-12-25/27）。",
        punch="装机少一半，锌铝镁产量只少一成。",
        foot="说明：装机为 1—11 月同比；产量为较高点回落幅度，口径不同。")

    kpi_row(ax, [
        ("1—11 月装机", "142GW", "同比 -48.34%", RED),
        ("锌铝镁产量", "-9.7%", "较高点回落幅度", NAVY),
        ("锌铝镁-热卷价差", "750—900 元", "高位 1,800 元/吨", SLATE),
        ("组件单瓦净利", "0.031 元", "650W 组件，均价 0.702 元/瓦", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "价差为什么掉：三件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("需求", "1—11 月装机 -48.34%，组件排产 12 月降到 38.18GW"),
        ("供给", "锌铝镁产线转过来容易、转回去难，产量只回落 9.7%"),
        ("价格", "价差从 1,800 元收窄到 830—900 元，部分下探 750 元"),
        ("招标", "年底招标放量 981%，是业主抢便宜，不是装机反转"),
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
        "价差三段",
        "锌铝镁板卷与热卷价差（元/吨）",
        source="来源：Mysteel（2026-12-25/27）。",
        punch="1,800 → 900 → 750。",
        foot="说明：为市场报价区间，部分资源下探至 750 元/吨。")

    vbars(ax, [
        ("高位", 1800, SLATE),
        ("现在\n（区间上沿）", 900, NAVY),
        ("部分资源", 750, RED),
    ], x0=0.140, base_y=0.385, max_h=0.275, width=0.200, gap=0.150,
        scale=2000.0, label_size=7.6, value_size=10.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "价差就是加工费：价差宽，钢厂赚钱；价差窄，钢厂和支架厂一起熬",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "装机少一半、产量只少一成，多出来的供给只能在价格上找出口。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_价差变化")


def fig3():
    fig, ax = page(
        "三层账",
        "光伏支架这条链：钢厂、支架厂、电站",
        source="来源：Mysteel（2026-12-25/27）。",
        punch="支架是铲子，铲子太多，谁都不赚钱。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("钢厂", NAVY, "加工费变薄",
         "热卷镀锌铝镁；\n产线转过来\n容易、转回去\n难；\n产量较高点\n仅回落 9.7%；\n与热卷价差\n从 1,800 元\n跌到 750—900\n元/吨。",
         "状态", "供给没出清"),
        ("支架厂", RED, "赚加工费",
         "原料便宜了、\n招标价也降了；\n按吨卖、毛利薄；\n部分厂转做\n跟踪支架、\n海外项目，\n想从卖钢件\n转向卖系统。",
         "状态", "两头受挤"),
        ("电站", TEAL, "低价招标",
         "12 月 14—20 日\n招标 9,227MW、\n环比 +981%；\n组件中标价\n0.736 元/瓦；\n组件单瓦\n净利 0.031 元；\n初始投资下降。",
         "状态", "抢便宜"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
