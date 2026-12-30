# -*- coding: utf-8 -*-
"""《亏本单不接了：锂电利润涨55%，账期缩到60天》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "锂电产业链：2026 年前三季度",
        source="来源：证券时报（2026-12-28）、万联证券研报。",
        punch="收入涨 66%，利润涨 55%，账期缩到 60 天。",
        foot="说明：为锂电产业链上市公司合计口径，不代表全部企业。")

    kpi_row(ax, [
        ("合计营业收入", "1.06 万亿", "10,563.59 亿元，+66.05%", NAVY),
        ("合计归母净利", "971.54 亿", "同比 +55.14%", RED),
        ("行业账期", "60 天", "大部分月结，紧张环节 30 天", SLATE),
        ("磷酸铁锂提价", "2,000 元/吨", "龙头 7 月发函，同行跟涨", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么敢不接亏本单：三件事同时发生", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("需求", "储能爆单、动力装车增长，产线满负荷、产能利用率高"),
        ("供给", "新增电池产能备案暂停，企业主动调整投资计划"),
        ("心态", "从「以价换量」转向保利润、保现金流，报价回归成本"),
        ("账期", "两联盟倡议中小企业账期不超 60 天，头部电池厂表态支持"),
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
        "账期三段",
        "锂电材料供应商的回款周期（天）",
        source="来源：证券时报（2026-12-28）、两联盟倡议（2026-06-29）。",
        punch="从三个月，到 60 天，紧张环节 30 天。",
        foot="说明：为行业普遍口径与倡议要求，不同企业、不同客户存在差异。")

    vbars(ax, [
        ("过去常见\n账期", 90, SLATE),
        ("当前行业\n普遍", 60, NAVY),
        ("紧缺环节", 30, RED),
    ], x0=0.140, base_y=0.385, max_h=0.275, width=0.200, gap=0.150,
        scale=100.0, label_size=7.6, value_size=10.5, unit=" 天")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "账期缩一个月，等于同样销售额少垫一个月的钱",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "两联盟倡议：中小企业供应商账期自交付或验收之日起最长不超过 60 个自然日。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_账期变化")


def fig3():
    fig, ax = page(
        "三层账",
        "锂电这条链：材料、电芯、客户",
        source="来源：证券时报（2026-12-28）。",
        punch="从谁便宜谁活，到谁有利润谁活。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("材料", NAVY, "回归成本",
         "正极、负极、\n电解液、隔膜；\n高端规格偏紧，\n普通规格仍过\n剩；\n龙头涨价、\n同行跟涨；\n不再接亏本单。",
         "变化", "报价回归成本"),
        ("电芯", RED, "满产保交付",
         "产线满负荷、\n产能利用率高；\n新增备案暂停；\n部分产线接\n代工单，收\n固定加工费；\n账期缩到 60 天。",
         "变化", "保利润与现金"),
        ("客户", TEAL, "算全周期",
         "招标从看价格，\n转向看全生命\n周期价值；\n储能爆单、\nAIDC 配储\n成新场景；\n钠电开始分流。",
         "变化", "价值战抬头"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
