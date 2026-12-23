# -*- coding: utf-8 -*-
"""《客户备货多三成，深圳代工厂却不敢接：提货要等5个月》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "代工厂的反常选择",
        source="来源：财联社（2026-12-19，转引自 ZAKER）。",
        punch="订单是纸面的，现金是账上的。",
        foot="说明：为单家受访企业情况，不代表全行业。")

    kpi_row(ax, [
        ("客户备货订单", "+30%", "比往年多约三成", NAVY),
        ("提货等待", "5个月", "以往 1—2 个月周转", RED),
        ("单件毛利", "0.5—1元", "手环、手表代工", TEAL),
        ("代工利润率", "1%—2%", "往年 3%—5%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么订单多了反而不想接", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("账期", "60—90 天，从客户提货那天才开始算"),
        ("提货", "以往 1—2 个月周转完，如今客户 3—5 个月才来"),
        ("垫资", "料、人工、包装全是工厂先掏钱，货压在仓里"),
        ("利润", "单件毛利几毛钱，资金占用吃掉近一半毛利"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.120, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "资金占用成本",
        "同一笔订单，拖 6 个月贵多少",
        source="来源：财联社（2026-12-19），按年化 5% 资金成本测算。",
        punch="占用期从 1 个月拖到 6 个月，成本放大 6 倍。",
        foot="说明：单笔订单资金占用成本占订单金额比例，单位 %。")

    vbars(ax, [
        ("占用 1 个月\n（%）", 0.42, SLATE),
        ("占用 6 个月\n（%）", 2.50, RED),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.160, gap=0.170,
        scale=3.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "资金占用成本从 0.42% 升到 2.5%，放大 6 倍", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "整笔订单毛利率本来只有几个点，光资金成本就吃掉近一半。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_资金占用")


def fig3():
    fig, ax = page(
        "三层账",
        "为什么客户不来提货",
        source="来源：财联社、Omdia、集邦咨询（2026）。",
        punch="代工厂的仓库，是下游库存的最后一站。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("品牌客户", NAVY, "先备货、后提货",
         "怕存储再涨，\n提前下备货单，\n订单比往年多\n三成。终端卖\n得慢，库存压\n着，就拖着不\n提货。",
         "转嫁", "把库存风险\n推给代工厂。"),
        ("代工厂", RED, "被两头挤",
         "单件毛利 5 毛\n到 1 块，靠\n周转维持。货\n做完不能交，\n账期从提货才\n起算，现金被\n占死。",
         "垫资", "订单越多，\n垫得越多。"),
        ("终端需求", TEAL, "量没起来",
         "三季度全球智\n能音频设备出\n货 -3.5% 至\n1.18 亿台；可\n穿戴出货微增，\n均价创新高。",
         "偏冷", "涨价压住了\n换新意愿。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
