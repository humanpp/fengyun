# -*- coding: utf-8 -*-
"""《人民币升到 6.66，100 万美元订单少换 32 万》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "同一笔钱，两个数",
        "100 万美元，一年少换 32 万",
        source="来源：中国外汇交易中心中间价；浙江省贸促会 2026-09。",
        punch="汇率不动声色地把利润拿走，账单上却找不到这一行。",
        foot="说明：按中间价口径测算，企业实际结汇价含点差与手续费。")

    kpi_row(ax, [
        ("一年前", "7.1008", "100 万美元 = 710 万", GRAY),
        ("现在", "6.66", "100 万美元 = 666 万", RED),
        ("少换", "32 万", "什么都没做", NAVY),
        ("一年升值", "约 5.9%", "从 7.13 到 6.66", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "利润率是怎么被吃掉的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("报价时", "1 美元 = 7.1 元，成本按这个汇率算。"),
        ("收款时", "1 美元 = 6.66 元，收入按这个汇率换。"),
        ("中间差", "0.44 元 / 美元，就是汇兑损失。"),
        ("放大看", "毛利 15% 的订单，毛利率掉到 9.4%。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_一笔订单的换算")


def fig2():
    fig, ax = page(
        "从持有到结汇",
        "四年没见过的转向",
        source="来源：国家外汇管理局 2026；经济观察报 2026-11-30。",
        punch="利息抵不上汇兑损失，聪明账变成亏本账。",
        foot="说明：结汇率、购汇率为市场主体月度统计口径。")

    vbars(ax, [
        ("9—10 月\n结汇率", 64.3, NAVY),
        ("9—10 月\n购汇率", 59.3, TEAL),
        ("企业\n套保率", 33.6, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=80.0, label_size=8.2, value_size=12.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "还有三分之二的企业在汇率上裸奔", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "结汇率较 8 月升 2.8 个百分点；套保率 33.6%，较 2025 年升 3.7 个百分点。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_从持有到结汇")


def fig3():
    fig, ax = page(
        "三种结构，三种感受",
        "升值是好是坏，取决于你的美元收支",
        source="来源：国家外汇管理局、行业调研 2026。",
        punch="宏观有韧性，微观可能很脆弱。",
        foot="说明：结构划分按美元收支净敞口，实际操作还需考虑账期与套保。")

    columns(ax, [
        ("净收入", RED, "纯出口",
         "原料在国内买，\n收入是美元。\n\n升值就是\n直接减利润。\n\n毛利率越低，\n伤得越重。",
         "对策", "锁汇、缩账期、\n改报价币种。"),
        ("基本对冲", NAVY, "两头在外",
         "进料加工，\n美元进也美元出。\n\n升值对利润\n影响有限。\n\n但现金流仍受\n账期影响。",
         "状态", "相对从容，\n不必过度反应。"),
        ("净支出", TEAL, "进口为主",
         "进口设备、\n进口原料多。\n\n升值反而\n降低成本。\n\n是少数受益者。",
         "注意", "别把运气\n当成能力。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三种结构")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
