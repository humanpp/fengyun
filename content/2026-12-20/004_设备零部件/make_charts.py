# -*- coding: utf-8 -*-
"""《造芯片的机器不缺订单，缺的是一颗阀门和一块陶瓷件》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, flow)


def fig1():
    fig, ax = page(
        "四个数",
        "设备零部件的紧张程度",
        source="来源：中信建投研报（2026-12-08）、公开报道与行业统计（2026）。",
        punch="定价权，从整机厂转到了零件厂。",
        foot="说明：扩产周期与交期为机构口径，不同品类差异较大。")

    kpi_row(ax, [
        ("扩产周期", "12—18个月", "供给弹性很弱", RED),
        ("被点名环节", "4类", "阀门、陶瓷件、射频电源、气箱", NAVY),
        ("8英寸代工", "+5%—20%", "2026 年调价区间", TEAL),
        ("成熟制程交期", "30周", "部分一体化大厂", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么订单满、交付慢", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("需求集中", "晶圆厂扩产，设备订单一次砸向少数整机厂"),
        ("扩产慢", "零件线 12—18 个月，还要过客户验证"),
        ("难切换", "换一颗阀门要重跑设备与工艺验证"),
        ("结果", "零件交期延长，价格涨，利润留在零件端"),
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
        "涨价怎么传",
        "从晶圆厂一路挤到一颗阀门",
        source="来源：中信建投研报（2026-12-08）、公开报道整理。",
        punch="需求按季度来，产能按年建。",
        foot="说明：为产业链传导示意，不指向具体企业。")

    flow(ax, [
        ("晶圆厂", "扩产买设备", NAVY),
        ("设备厂", "订单排满", TEAL),
        ("零部件厂", "交期延长", RED),
        ("价格", "定价权上移", SLATE),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025)

    card(ax, 0.045, 0.290, 0.900, 0.270, LIGHT, face="white")
    ax.text(0.068, 0.532, "四类零件，缺一个整机就出不去", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.514, 0.514], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("阀门管路", "送超纯气体液体，不能漏、不能生锈、不能掉杂质"),
        ("陶瓷件", "刻蚀腔内衬与静电卡盘，耐高温、耐腐蚀、要极平"),
        ("射频电源", "激发等离子体的心脏，输出稳不稳决定线宽"),
        ("气体控制箱", "十几种气体按比例配，差一点良率就掉"),
    ]
    y = 0.474
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.048

    save(fig, "图2_涨价怎么传")


def fig3():
    fig, ax = page(
        "四类卡点",
        "各自卡在哪里",
        source="来源：公开研报与报道整理。",
        punch="难点不在做出来，在敢不敢用。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("阀门管路", NAVY, "不能漏",
         "超纯气体与\n\n液体进腔体。\n\n要求不漏、\n\n不生锈、不\n\n掉杂质。高\n\n端密封件依\n\n赖进口。",
         "卡在", "洁净度与\n寿命。"),
        ("陶瓷件", RED, "良率难",
         "刻蚀腔内衬\n\n与静电卡盘。\n\n耐高温、耐\n\n腐蚀、要绝\n\n缘，还要做\n\n得极平。大\n\n尺寸良率低。",
         "卡在", "大尺寸\n一致性。"),
        ("射频电源", TEAL, "稳不稳",
         "刻蚀与沉积\n\n设备的心脏。\n\n输出稳不稳，\n\n决定线宽准\n\n不准。长期\n\n稳定性要时\n\n间验证。",
         "卡在", "长期稳\n定性。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_四类卡点")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
