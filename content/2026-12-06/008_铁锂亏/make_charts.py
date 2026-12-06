# -*- coding: utf-8 -*-
"""《一吨磷酸铁锂卖四万，按成本算还亏五千二》配套图表

事实口径：
  · 固相法成本 45181.15 元/吨、液相法 39039.2 元/吨（Mysteel 按当期锂价测算）。
  · 12 月 1 日动力型 39950、储能型 36950；12 月 4 日 42000、40800（CCMN）。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "卖四万，成本四万五",
        "磷酸铁锂：两种工艺成本与两类售价（元/吨）",
        source="来源：我的钢铁网 2026-12-04；长江有色金属网 2026-12-04。",
        punch="固相法卖动力型，一吨亏 5231 元。",
        foot="说明：成本按当期碳酸锂价格测算，不含运费与财务费用。")

    hbars(ax, [
        ("固相法成本", 45181, RED),
        ("液相法成本", 39039, SLATE),
        ("动力型售价", 42000, NAVY),
        ("储能型售价", 40800, TEAL),
    ], x_right=0.780, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{:,.0f} 元", label_size=8.2, value_size=9.0, scale=45181)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "一亏一赚，同一种产品", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("固相法", "45181 成本卖 42000，每吨亏 3181 元。"),
        ("液相法", "39039 成本卖 42000，每吨赚 2961 元。"),
        ("12 月 1 日", "动力型 39950 时，固相法每吨亏 5231 元。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.172, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_成本与售价")


def fig2():
    fig, ax = page(
        "三头涨，一头降",
        "成本为什么压不下去",
        source="来源：第一财经 2026-12；我的钢铁网 2026-12-04。",
        punch="加工费修的是亏损，不是利润。",
        foot="说明：成本构成按公开报价拆分，未含全部辅材。")

    flow(ax, [
        ("碳酸锂", "8.7 万元/吨\n占成本大头", RED),
        ("磷酸铁", "15700—16300\n唯一在降", GRAY),
        ("磷硫辅料", "硫磺、硫酸\n硫酸亚铁上涨", NAVY),
        ("加工费", "打得低于成本线\n三年没修回来", SLATE),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "为什么亏了三年还不停产", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("折旧", "停产照提，开工亏现金流，停产亏折旧。"),
        ("客户", "正极要认证，停供就换人，回来要重新排队。"),
        ("现金流", "亏本卖还有回款，停产一分钱没有。"),
        ("结果", "全行业过剩，产能却停不下来。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_涨价的三条路")


def fig3():
    fig, ax = page(
        "同一轮涨价，三种命运",
        "谁在修复，谁在挣扎",
        source="来源：长江有色金属网 2026-12-04；第一财经 2026-12。",
        punch="头部 7 天交付，中小开工不到一半。",
        foot="说明：三类企业为公开信息归纳。")

    columns(ax, [
        ("一体化", NAVY, "有磷有锂",
         "· 自有磷源铁源\n"
         "· 锂盐配套\n"
         "· 成本线最低\n"
         "· 抗波动能力强\n"
         "· 利润先修复",
         "样本", "头部正极企业\n上半年净利\n同比 +853%"),
        ("头部专营", RED, "满产满销",
         "· 高压实产品\n"
         "· 交付压到 7 天\n"
         "· 加工费先上调\n"
         "· 客户认证在手\n"
         "· 订单向高端集中",
         "处境", "涨价能落地\n但要扩产\n还得看锂价"),
        ("中小低端", GRAY, "开工不足",
         "· 做普通规格\n"
         "· 开工不到 50%\n"
         "· 没有议价权\n"
         "· 涨价跟不上\n"
         "· 标准一立就出清",
         "处境", "亏现金流\n也停不下来\n等着被整合"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三类企业")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
