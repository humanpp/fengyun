# -*- coding: utf-8 -*-
"""《800万件压铸产能等订单，佛山压铸厂上半年利润下滑》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "压铸：从双增到双降",
        source="来源：南方财经（2026-12-20）、公开报道整理。",
        punch="一个零件，一条产线，一年能做 800 万件。",
        foot="说明：企业数据来自公开报道，行业产能为测算口径。")

    kpi_row(ax, [
        ("2024 营收", "62.47亿", "同比 +22.46%", NAVY),
        ("2024 归母净利", "1.15亿", "同比 +128.16%", TEAL),
        ("行业后地板产能", "800万件", "按年产能计", RED),
        ("市场增速", "1%", "从 9.4% 掉下来", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "上半年为什么双降", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("原料", "铝价高位，ADC12 铝合金锭 2.06 万—2.08 万元/吨"),
        ("客户", "部分客户车型换代，老模具作废、出货减少"),
        ("汇率", "外销占比过半个，人民币升值带来汇兑损失"),
        ("产能", "6000 吨以上压铸机集中投产，800 万件等订单"),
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
        "增速掉下来",
        "报道中提及的市场增速",
        source="来源：南方财经（2026-12-20）。",
        punch="9% 的时候能消化产能，1% 只能抢订单。",
        foot="说明：单位 %，为报道口径，未披露具体统计区间。")

    vbars(ax, [
        ("此前\n（%）", 9.4, SLATE),
        ("当前\n（%）", 1.0, RED),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.160, gap=0.170,
        scale=10.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "增速从 9.4% 掉到 1%，新产能只能去抢别人的订单", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "6000 吨以上压铸机集中投产，后地板年产能约 800 万件。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_增速掉下来")


def fig3():
    fig, ax = page(
        "三层账",
        "压铸的钱被谁吃掉",
        source="来源：公开报道与行业资料整理。",
        punch="最热的时候，也是产能最贵的时候。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("成本端", NAVY, "三笔硬支出",
         "大压铸机几千\n万元一台，折\n旧照走；大型\n模具几百万元，\n车型换代就要\n重开；良率爬\n坡报废全是钱。",
         "吃掉利润", "设备、模具、\n良率三道口。"),
        ("客户端", RED, "跟着车型走",
         "一个后地板模\n具只服务一款\n车。客户换代，\n老模具作废、\n出货减少。头\n部靠高端新车\n撑，中小被抽\n单。",
         "被绑定", "订单跟着车\n型走，车型\n跟着市场走。"),
        ("行业端", TEAL, "产能过剩",
         "6000 吨以上\n设备集中投产，\n后地板年产能\n约 800 万件。\n市场增速掉到\n1%，新产能只\n能抢单。",
         "后遗症", "热的时候扩\n产，冷的时候\n还债。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
