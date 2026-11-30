# -*- coding: utf-8 -*-
"""
《九家光伏龙头亏了 278 亿，钱去哪了》配套图表

事实口径：
  · 行业年度盘点：九家龙头合计亏损约 278 亿元（2026-11-29—30 行业资讯汇总）。
  · 隆基 BC 组件前三季度销量同比 +118.58%（人民日报 2026-11-29）。
  · 阳光电源储能发货同比 +43%；锦浪 5.44 亿募资转投储能。
  · 前三季度全球储能电芯出货同比 +82.28%（InfoLink）。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "278 亿，是产能过剩的账单",
        "九家龙头的合计亏损，来自价格跌破成本线",
        source="来源：2026-11-29—30 行业年度盘点。合计口径，个体亏损额以各公司财报为准。",
        punch="不是卖不出去，是卖出去了也不赚钱。",
        foot="事实来源：九家龙头合计亏损约 278 亿元（媒体汇总口径）。")

    card(ax, 0.045, 0.500, 0.900, 0.170, RED, lw=1.3)
    ax.text(0.070, 0.628, "九家龙头合计亏损", fontsize=8.6, color=RED,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.070, 0.556, "约 278 亿元", fontsize=26.0, color=RED,
            weight="bold", ha="left", va="center", zorder=7)

    card(ax, 0.045, 0.300, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.438, "亏出来的三步", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.418, 0.418], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("扩产", "硅料暴涨，全行业扩产，谁有产能谁赚钱。"),
        ("释放", "2024—2025 年产能集中投产，供给一下子多出来。"),
        ("崩塌", "组件价格跌破成本线，卖一片亏一片。"),
    ]
    y = 0.382
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.5, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_两百七十八亿")


def fig2():
    fig, ax = page(
        "亏的不是「光伏」，是「标准品」",
        "同一条产业链上，不同的位置处境完全不同",
        source="来源：公开报道（人民日报 2026-11-29；2026-11-29—30 行业资讯）。",
        punch="标准品没有定价权，差异化才有议价空间。",
        foot="说明：本图为环节对比，不指向任何具体企业的经营评价。")

    columns(ax, [
        ("标准品环节", RED, "价格由供需决定",
         "· 硅料、硅片、电池片、组件\n"
         "· 产品同质，客户只比报价\n"
         "· 产能过剩时，价格跌破成本\n"
         "· 开工亏现金，不开工亏折旧",
         "处境", "卖得越多，亏得越多。\n这 278 亿主要出在这里。"),
        ("差异化环节", NAVY, "能拿到溢价",
         "· 转换效率更高的技术路线\n"
         "· 隆基 BC 组件前三季度销量 +118.58%\n"
         "· 光储一体的系统方案\n"
         "· 储能逆变器与系统集成",
         "处境", "客户买的是「效果」，\n不是「每瓦多少钱」。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图2_谁在赚钱")


def fig3():
    fig, ax = page(
        "三条出路，都不在原来那条路上",
        "从卖产品，走到卖方案和服务",
        source="来源：基于公开报道的产业观察。",
        punch="反内卷：第一件止血，第二件治本，第三件找出路。",
        foot="说明：本图为路径归纳，不构成对任何企业的战略评价。")

    flow(ax, [
        ("限低价投标", "最直接\n但难认定成本", GRAY),
        ("产能整合", "让落后产能退出\n需要时间", SLATE),
        ("技术创新", "用技术门槛\n替代价格门槛", NAVY),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "为什么集体押注储能", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("价格不透明", "系统集成涉及电芯、PCS、EMS、消防，客户难直接比价。"),
        ("有服务属性", "调试、运维、参与电力交易，是持续收入。"),
        ("市场在长", "前三季度全球储能电芯出货同比 +82.28%。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=TEAL, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图3_三条出路")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
