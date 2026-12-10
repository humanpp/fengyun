# -*- coding: utf-8 -*-
"""《谐波减速器排到明年底，丝杠良率只有六成》配套图表

事实口径：
  · 执行器约占整机物料 35%，加关节模组接近 60%；丝杠 18%—22%；电机约 10%。
  · 来福上半年产能利用率 95.1%、在手订单超 40 万台；绿的排产到 2027 年末。
  · 国产丝杠良率约六成，海外成熟厂 80%—90%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "钱花在物理件上，不在大脑上",
        "人形机器人整机物料成本结构（%）",
        source="来源：按特斯拉 Optimus 拆解口径，行业汇总 2026-12。",
        punch="14 根丝杠，占整机物料成本近两成——是价值量最高的单一零件。",
        foot="说明：拆解口径因机型与设计方案不同而有差异。")

    hbars(ax, [
        ("关节模组整体", 60, RED),
        ("执行器", 35, NAVY),
        ("滚柱丝杠", 20, TEAL),
        ("无框力矩电机", 10, SLATE),
    ], x_right=0.800, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{}%", label_size=8.8, value_size=10.0, scale=60.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "三个零件，三种处境", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("谐波减速器", "订单排到 2027 年末，产能追着订单扩，但价格在降。"),
        ("RV 减速器", "产线建好了没跑满，因为人形只用 2—4 个。"),
        ("滚柱丝杠", "定点一堆、样品在送，国产良率只有六成。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.186, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_钱花在哪")


def fig2():
    fig, ax = page(
        "只有谐波在真放量",
        "产能、订单与利用率",
        source="来源：公司公开信息与行业汇总 2026-12。",
        punch="95.1% 的利用率是满产；32.71% 的毛利率是四年低位。",
        foot="说明：在手订单为企业披露值，实际交付受客户验收节奏影响。")

    columns(ax, [
        ("绿的谐波", NAVY, "排到 2027 年末",
         "· 月产能 5 万→12 万台\n"
         "· 宇树三年 11 万台\n"
         "· 锁定 28 亿元订单\n"
         "· 全年目标上调到 80 万台\n"
         "· 前三季营收 +45.3%",
         "代价", "毛利率 32.71%\n2021 年以来\n低位"),
        ("来福谐波", RED, "在手订单 40 万台",
         "· 单月产能 3.96→8 万台\n"
         "· 上半年产量 25.69 万台\n"
         "· 利用率 95.1%\n"
         "· 出货 23.95 万台 +112%\n"
         "· 收入 1.42 亿元 +80.1%",
         "看点", "毛利率\n19.8%→27.3%\n量摊薄了固定成本"),
        ("丝杠环节", TEAL, "批量还没开始",
         "· 国产良率约六成\n"
         "· 海外成熟厂 80%—90%\n"
         "· 双林定价 499 元/根\n"
         "· 五洲新春排产每天 400 台\n"
         "· 北特昆山规划 260 万套",
         "卡点", "高精度螺纹磨床\n进口为主\n调试要半年到一年"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_产能与订单")


def fig3():
    fig, ax = page(
        "卡在螺纹磨削这一道",
        "滚柱丝杠的四道工序",
        source="来源：行业公开技术资料汇总，2026-12。",
        punch="60% 与 85% 的良率差，摊到成本上是 40%。",
        foot="说明：工序划分为通用工艺路径，不同企业顺序略有差异。")

    flow(ax, [
        ("毛坯与车削", "棒料下料\n粗车成型", GRAY),
        ("热处理", "淬硬到\nHRC60 以上", NAVY),
        ("螺纹磨削", "牙型、导程\n表面粗糙度", RED),
        ("检测装配", "精度衰减\n与寿命验证", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "为什么良率差二十个点，成本差四成", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("良率 60%", "每出一根合格品，要摊掉 1.67 根的成本。"),
        ("良率 85%", "只摊 1.18 根，同一道工序成本降约四成。"),
        ("最难的一步", "螺纹磨削：牙型、导程累积误差、表面粗糙度。"),
        ("设备现实", "新机出厂精度合格只是起点，跑一年后精度衰减才算数。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.176, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_卡在哪")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
