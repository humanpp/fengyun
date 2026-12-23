# -*- coding: utf-8 -*-
"""《订单只够做7天，大朗毛织厂12月就放假到明年3月》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "纺织链：订单、开工、库存",
        source="来源：隆众资讯（2026-11-26、12-10）、第一纺织网（2026-12）。",
        punch="订单只够做一周，机器开着就是烧钱。",
        foot="说明：开工率与订单天数为机构样本调研口径。")

    kpi_row(ax, [
        ("大朗一家厂", "放假3个月", "12-01 起至明年 3 月", RED),
        ("织造订单天数", "6.84天", "江浙终端平均，11-26", NAVY),
        ("织造开工率", "47.15%", "江浙，12-10", TEAL),
        ("坯布库存", "近40天", "佛山部分常规品种", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么开机不如停机", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("订单", "平均只够机器开 6.84 天，七天后无单可排"),
        ("成本", "电费、工资、折旧照付，开机一小时烧一小时"),
        ("库存", "坯布堆到 30—40 天，成品卖不掉还占资金"),
        ("选择", "把检修、轮休、年假并到 12 月，止损保现金"),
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
        "三组开工率",
        "织造、印染都不足五成",
        source="来源：隆众资讯（2026-11-26、12-10）。",
        punch="织机、染缸，两头都在降负荷。",
        foot="说明：单位 %，江浙地区样本企业加权开工率。")

    vbars(ax, [
        ("织造\n11-26（%）", 47.81, SLATE),
        ("织造\n12-10（%）", 47.15, NAVY),
        ("印染\n12-10（%）", 48.44, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.140, gap=0.105,
        scale=60.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "织造开工不到五成，印染开工也不到五成", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "长丝产销率 12 月 8 日一度掉到 23.8%，坯布库存堆到 30 天以上。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三组开工率")


def fig3():
    fig, ax = page(
        "三层账",
        "这条链谁先扛不住",
        source="来源：公开报道与行业调研整理。",
        punch="订单碎成小单，机器反而排不满。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("需求端", NAVY, "订单变碎",
         "品牌先下几\n十件试销，\n卖得动再返\n单。总量未必\n少，连续性却\n没了。订单只\n剩 6.84 天。",
         "变化", "小单快反，\n大批量没了。"),
        ("成本端", RED, "越不转越亏",
         "社保按实缴。\n柯桥蒸汽阶\n梯计价，11\n月每吨加 8\n元，用量少\n的一吨汽掏\n257—281 元。",
         "挤压", "开工不足还\n要多付单价。"),
        ("现金端", TEAL, "停机止损",
         "开机一小时\n烧一小时钱。\n检修、轮休、\n年假并进 12\n月，拉长假\n期守现金流。",
         "选择", "放假不是垮\n是算清了账。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
