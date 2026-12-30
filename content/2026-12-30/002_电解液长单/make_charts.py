# -*- coding: utf-8 -*-
"""《宁德锁定3年225万吨电解液，六氟还在6.9万徘徊》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "三年 225 万吨：电解液大单",
        source="来源：SMM（2026-12-29）、天赐材料公告（2026-12-28）。",
        punch="量大到包下七成产能，价还在地板上。",
        foot="说明：采购量为预计数，最终以双方实际订单为准。")

    kpi_row(ax, [
        ("协议期", "2027—2029 年", "三年，年均约 75 万吨", NAVY),
        ("预计采购量", "225 万吨", "宁德时代向天赐供应链采购", RED),
        ("天赐现有电解液产能", "105 万吨/年", "六氟折固约 14.5 万吨", TEAL),
        ("电解液现货价", "26,750 元/吨", "磷酸铁锂用，12-29 持平", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么锁量不锁价：四件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("供应", "电解液一断就停线，产能多时也要锁长期供应"),
        ("价格", "26,750 元/吨已在低位，再压没人保质量"),
        ("排产", "12 月锂电排产 266GWh、环比 -17.6%，下游只买刚需"),
        ("满产", "天赐电解液与六氟产能利用率已基本满产"),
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
        "三种料",
        "同一个电解液桶里，三种原料的价格（元/吨）",
        source="来源：SMM（2026-12-29）、生意社（2026-12-29）。",
        punch="电解液 2.68 万，六氟 6.9 万，碳酸锂 8.85 万。",
        foot="说明：品种不同、单位同为元/吨，仅作价格对照，不代表成本占比。")

    vbars(ax, [
        ("电解液\n（磷酸铁锂用）", 26750, TEAL),
        ("六氟磷酸锂", 69000, NAVY),
        ("电池级碳酸锂", 88500, RED),
    ], x0=0.060, base_y=0.385, max_h=0.275, width=0.190, gap=0.120,
        scale=100000.0, label_size=7.4, value_size=10.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "六氟、电解液 12 月 29 日均持平；碳酸锂微涨 0.57%",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "添加剂分化：VC 继续跌，LiFSI 因供需偏紧月内大幅上涨。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三种料")


def fig3():
    fig, ax = page(
        "三层账",
        "电解液这条链：上游、中游、下游",
        source="来源：SMM、公开报道（2026-12）。",
        punch="两端硬、中间挤，涨价要两个条件同时成立。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("上游", NAVY, "成本刚性",
         "锂矿、碳酸锂\n价格 8.85 万\n元一吨；\n六氟磷酸锂\n6.9 万元一吨，\n贴近成本线；\n小厂亏钱、\n大厂靠一体化\n硬撑。",
         "卡点", "成本下不来"),
        ("中游", RED, "两头受挤",
         "电解液 2.68\n万一吨；\n外购六氟的厂\n库存一跌就亏；\n客户按季度\n议价、年降；\n产能 105 万吨\n以上，过剩。",
         "卡点", "议价最弱"),
        ("下游", TEAL, "锁量控价",
         "宁德时代锁\n三年 225 万吨；\n亿纬锂能锁\n45 万吨；\n12 月排产\n266GWh，\n环比 -17.6%；\n用长约把低价\n固定下来。",
         "结果", "拿量压价"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
