# -*- coding: utf-8 -*-
"""《首条车载全固态电池线投产，一年产能只够装十几辆车》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, flow)


def fig1():
    fig, ax = page(
        "四个数",
        "全固态中试线的真实规模",
        source="来源：中科源本（2026-12-10）、《2026 中国固态电池行业发展蓝皮书》。",
        punch="一条 1MWh 的线，产出的是数据不是车。",
        foot="说明：装车数按 60—80 度电/辆换算，仅作量级对比。")

    kpi_row(ax, [
        ("首条车载线", "1MWh", "一年够装 12—16 辆车", RED),
        ("在跑中试线", "20+条", "已建成及在建", NAVY),
        ("单线产能", "0.2—2GWh", "按行业蓝皮书", TEAL),
        ("集中窗口", "2026—2027", "中试线投产期", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "把 1MWh 换算成车，是个什么量级", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("首条线", "1000 度电，按每车 60—80 度，够装 12—16 辆"),
        ("0.2GWh", "20 万度电，供两三千辆车"),
        ("2GWh", "200 万度电，供一万多辆车"),
        ("现实", "最大中试线，也只相当于一条小产线"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.152, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "一条线的四道工序",
        "这次投产打通了哪几步",
        source="来源：中科源本（2026-12-10）、公开报道整理。",
        punch="把工艺跑通，比把产能做大更急。",
        foot="说明：为工艺流程示意，不指向具体企业。")

    flow(ax, [
        ("电解质合成", "硫化物怕水", NAVY),
        ("成膜", "连续稳定", TEAL),
        ("电芯叠层", "对准压实", RED),
        ("送样验证", "先跑数据", SLATE),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025)

    card(ax, 0.045, 0.290, 0.900, 0.270, LIGHT, face="white")
    ax.text(0.068, 0.532, "全固态要过的四道关", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.514, 0.514], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("材料关", "硫化物遇水产腐蚀气体，整条线要在极干燥环境跑"),
        ("界面关", "固体与固体硬碰硬，接触有缝，电阻大，充放会松"),
        ("工艺关", "怕水、怕压、怕高温，叠片、等静压、封装窗口窄"),
        ("成本关", "中试单颗成本远高于液态锂电，靠规模与良率摊薄"),
    ]
    y = 0.474
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.152, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.048

    save(fig, "图2_流程")


def fig3():
    fig, ax = page(
        "四道关",
        "哪一道都省不掉",
        source="来源：公开研报与行业资料整理。",
        punch="没有一道能靠钱一次砸过去。",
        foot="说明：为技术路线描述，不指向具体企业。")

    columns(ax, [
        ("材料与界面", NAVY, "最难的一道",
         "硫化物遇水\n\n产腐蚀气体，\n\n产线要极干\n\n燥。固体与\n\n固体接触有\n\n缝，电阻大。\n",
         "卡点", "硬碰硬的\n界面题。"),
        ("工艺与设备", RED, "窗口很窄",
         "叠片、等静\n\n压、封装，\n\n每一步窗口\n\n都窄。干燥\n\n房、等静压\n\n设备先受益。\n",
         "卡点", "先买设备\n再谈良率。"),
        ("成本与规模", TEAL, "贵很多",
         "中试单颗成\n\n本远高于液\n\n态锂电。要\n\n靠规模、良\n\n率、材料降\n\n价一起摊薄。\n",
         "卡点", "没有规模\n难谈降本。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_四道关")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
