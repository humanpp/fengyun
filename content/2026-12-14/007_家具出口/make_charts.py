# -*- coding: utf-8 -*-
"""《家具出口涨 13%，行业利润率只剩 1.5%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "两张表",
        "出口在涨，利润在崩",
        source="来源：海关总署、中国家具协会、佛山海关 2026。",
        punch="卖得更多了，赚得更少了。",
        foot="说明：出口额为货值口径，利润为规模以上企业统计口径。")

    kpi_row(ax, [
        ("佛山出口", "+13.2%", "前三季度 154.2 亿元", RED),
        ("全国利润", "−58.4%", "1—5 月 32.6 亿元", NAVY),
        ("营收利润率", "1.5%", "卖 100 元赚 1.5 元", SLATE),
        ("增加值", "−6.7%", "佛山 2025 年规上", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "两条曲线为什么分开", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("出口", "1—9 月 3,456.9 亿元，同比 +2.2%，9 月环比 +8.7%。"),
        ("利润", "1—5 月营收 −10.9%，利润 −58.4%，利润率 1.5%。"),
        ("差异", "货值涨、增加值跌，说明单价在往下走。"),
        ("含义", "用利润换份额，行业已没有降价空间。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_两张表")


def fig2():
    fig, ax = page(
        "1.5% 的位置",
        "比小超市还薄",
        source="来源：行业统计与公开资料 2026。",
        punch="任何一项成本动一动，就能把利润抹平。",
        foot="说明：净利率与营业收入利润率口径不同，此处仅作量级对照。")

    vbars(ax, [
        ("家具行业\n利润率", 1.5, RED),
        ("小超市\n净利率", 3.5, GRAY),
        ("制造业\n平均", 5.5, NAVY),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=7.0, label_size=8.2, value_size=12.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "木材涨 3%、运费涨 10%、汇率升 2%，都能抹掉利润", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "所以这个行业的老板，每天算的不是怎么多赚，是怎么不亏。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_利润率的对照")


def fig3():
    fig, ax = page(
        "一张网，不是一个厂",
        "佛山家具的真实优势",
        source="来源：央视网 2026-09-15；雨果跨境 2026。",
        punch="优势在“快”，不在“便宜”。",
        foot="说明：企业数量为公开报道口径，含制造与配套供应商。")

    columns(ax, [
        ("龙江", NAVY, "制造",
         "数千家家具制造\n及配套供应商。\n\n原材料采购半径\n最短不足 10 公里。\n\n上午接单、\n下午发货。",
         "强项", "快反、小批量、\n试错成本低。"),
        ("乐从", TEAL, "商贸",
         "全国首个\n“中国家具商贸之都”。\n\n已升级为楼宇化、\n展贸化的\n全球采购中心。",
         "强项", "接单与\n渠道能力。"),
        ("新方向", RED, "整装",
         "从卖单品\n到卖方案：\n瓷砖、灯具、橱柜、\n门窗一整套。\n\n门到门物流。",
         "代价", "组织复杂度\n与资金占用\n大幅上升。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_产业带的网")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
