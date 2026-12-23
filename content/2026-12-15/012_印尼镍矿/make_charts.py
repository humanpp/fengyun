# -*- coding: utf-8 -*-
"""《镍矿配额砍掉三分之一，不锈钢的成本被抬起来了》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "印尼的分量",
        "全球每两块镍，一块来自印尼",
        source="来源：环球时报 2026-07-27；SMM 2026-11。",
        punch="它不需要做什么，只需要“少卖一点”。",
        foot="说明：配额单位为吨，与金属吨不同口径。")

    kpi_row(ax, [
        ("镍矿配额", "3.79 → 2.5 亿吨", "同比 −34%", RED),
        ("HPM 系数", "17% → 30%", "基准价修正系数", NAVY),
        ("全球产量占比", "约 2/3", "储量占 42%—45%", SLATE),
        ("伴生金属", "征收新税", "钴、铁、铬", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么收紧：资源国的三件套", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("稳价", "此前镍价长期低于成本线，冶炼厂亏损。"),
        ("可持续", "高品位矿在快速消耗。"),
        ("升级", "从出口矿石转向出口高附加值产品。"),
        ("工具", "配额、HPM、特许权费、出口渠道，五层叠加。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_印尼的分量")


def fig2():
    fig, ax = page(
        "两头挤",
        "矿端涨，冶炼端亏",
        source="来源：环球时报、SMM 2026。",
        punch="配额少了，矿少了，冶炼厂开不满。",
        foot="说明：产能利用率为印尼旋转窑电炉冶炼厂口径。")

    vbars(ax, [
        ("去年\n产能利用率", 84.0, GRAY),
        ("目前\n产能利用率", 76.0, RED),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.160, gap=0.180,
        scale=100.0, label_size=8.2, value_size=12.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "HPM 部分品位基准价涨幅 95.1%—151.6%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "南苏拉威西、中苏拉威西几条生产线，产量已削减至 50% 以下。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_两头挤")


def fig3():
    fig, ax = page(
        "成本支撑与库存压制",
        "上有 28 万吨库存，下有 12.5 万成本线",
        source="来源：徽商期货沪镍周报 2026；长江有色 2026-10。",
        punch="成本支撑不等于价格会涨。",
        foot="说明：价格为元/吨口径，区间为机构测算的震荡区间。")

    columns(ax, [
        ("支撑", NAVY, "12.5 万元",
         "产业链下方\n极限现金成本\n约 125,400 元/吨。\n\n13 万元以下，\n所有纯镍工艺\n陷入亏损。",
         "效果", "成本线附近\n有强支撑。"),
        ("压制", RED, "26.1 万吨",
         "全球供应过剩量。\n\nLME 库存\n268,848 吨。\n\n即便主要园区\n减产 35%，\n仍难扭转。",
         "效果", "反弹高度\n受限。"),
        ("下游", TEAL, "不锈钢",
         "300 系产量增长，\n但库存持续累库。\n\n周度 743,865 吨，\n单周 +16,598 吨。\n\n钢厂已传减产。",
         "结果", "成本降不下来，\n需求起不来。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_成本与库存")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
