# -*- coding: utf-8 -*-
"""《电池片跌到0.255元一瓦，硅料在期货上先涨了》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars, flow)


def fig1():
    fig, ax = page(
        "四个数",
        "同一条链，三个方向",
        source="来源：我的钢铁网（2026-12-23）、生意社期货行情（2026-12-23）。",
        punch="期货在涨，电池片在跌，组件只赚一分。",
        foot="说明：价格为公开报价与机构调研口径。")

    kpi_row(ax, [
        ("电池片 183N", "0.255 元/瓦", "12 月 23 日补跌", RED),
        ("硅片 183N", "0.82 元/片", "排产 -3.47% 至 52.47GW", SLATE),
        ("多晶硅期货", "35,375 元/吨", "主力 +1.11%", NAVY),
        ("组件 210 TOPCon", "0.71 元/瓦", "分布式，12 月 23 日", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "三个价格为什么打架", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("硅料：预期定价", "期货交易减产预期，现货成交偏弱、库存高位"),
        ("电池片：现金定价", "对现金流敏感，硅片一跌它先补跌"),
        ("组件：订单定价", "卖项目订单，单瓦净利 1—3 分钱"),
        ("底色：过剩", "组件有效产能 798GW、产能利用率 60.92%"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.220, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "三层价格",
        "一瓦电从硅料到组件",
        source="来源：我的钢铁网（2026-12-23）。",
        punch="越靠近现金，越先跌。",
        foot="说明：各环节计价单位不同（元/千克、元/片、元/瓦），只按顺序展示，不做条形比较。")

    flow(ax, [
        ("多晶硅", "33—37 元/千克", NAVY),
        ("硅片", "0.82 元/片", TEAL),
        ("电池片", "0.255 元/瓦", RED),
        ("组件", "0.71 元/瓦", SLATE),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025)

    card(ax, 0.045, 0.290, 0.900, 0.270, LIGHT, face="white")
    ax.text(0.068, 0.532, "组件单瓦净利：1—3 分钱", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.514, 0.514], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("590W", "均价 0.695 元/瓦、成本 0.685 元，净利 0.01 元"),
        ("650W", "均价 0.702 元/瓦、成本 0.671 元，净利 0.031 元"),
        ("735W", "均价 0.710 元/瓦、成本 0.683 元，净利 0.027 元"),
        ("硅片", "183N 均价 0.82 元/片，排产环比 -3.47% 至 52.47GW"),
    ]
    y = 0.474
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.048

    save(fig, "图2_三层价格")


def fig3():
    fig, ax = page(
        "三层账",
        "谁在亏现金，谁在等出清",
        source="来源：我的钢铁网（2026-12-23/24）。",
        punch="产能利用率六成时，反弹都是减产换来的。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("硅料", NAVY, "预期在涨",
         "N 型致密料 33—37\n元/千克，成交偏\n弱；期货 2704 收\n35,375 元/吨、涨\n1.11%；头部报价\n坚挺，二三线低价\n流出；库存高位。",
         "预期", "期货交易减产，\n现货承受库存。"),
        ("电池片与硅片", RED, "现金最紧",
         "电池片 183N 补跌\n至 0.255 元/瓦；\n硅片 183N 0.82\n元/片，排产环比\n-3.47% 至\n52.47GW；各规格\n报价下调。",
         "最弱", "离现金近，最\n先跌。"),
        ("组件", TEAL, "薄利",
         "210 TOPCon 分布\n式 0.71 元/瓦；\n单瓦净利 1—3 分\n钱；有效产能\n798GW、产能利用\n率 60.92%、同比\n-25.06 个百分点。",
         "出清", "誰先降本，誰\n等到下一轮。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
