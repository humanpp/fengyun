# -*- coding: utf-8 -*-
"""《锌价2.4万一吨，镀锌厂开工率只有53%：谁在硬撑》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "锌：原料不便宜，下游不旺",
        source="来源：长江有色金属网（2026-12-21）、上海有色网、国海良时（2026-12-21）。",
        punch="原料不便宜，下游没有活。",
        foot="说明：开工率为样本企业周度调研口径，单位 %。")

    kpi_row(ax, [
        ("0#锌现货", "2.41万元", "12-21，元/吨", NAVY),
        ("镀锌开工率", "53.16%", "周度，样本企业", RED),
        ("压铸锌合金", "47.42%", "周度，样本企业", TEAL),
        ("氧化锌开工", "52.48%", "周度，样本企业", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "三个下游，各卡在哪", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("镀锌", "工地冬季停工，镀锌管、镀锌板订单不连续"),
        ("压铸合金", "拉链、卫浴、玩具、小五金，消费与出口双弱"),
        ("氧化锌", "轮胎、陶瓷、饲料，三个下游都在缩"),
        ("上游", "锌精矿不紧，库存高位；进口一吨亏三千四"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "三个开工率",
        "锌下游周度开工率",
        source="来源：上海有色网、国海良时期货研究所（2026-12-21）。",
        punch="最高的也只有五成三。",
        foot="说明：单位 %，样本企业周度调研口径。")

    vbars(ax, [
        ("镀锌\n（%）", 53.16, RED),
        ("压铸锌合金\n（%）", 47.42, NAVY),
        ("氧化锌\n（%）", 52.48, SLATE),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.140, gap=0.105,
        scale=60.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "镀锌 53.16%、压铸 47.42%、氧化锌 52.48%，都在五成上下", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "锌价 2.41 万元一吨没怎么跌，下游的机器却开不满。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三个开工率")


def fig3():
    fig, ax = page(
        "三层账",
        "这条链谁在硬撑",
        source="来源：公开报道与机构数据整理。",
        punch="价格靠成本撑，开工率骗不了人。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("上游矿与冶炼", NAVY, "价格跌不动",
         "锌精矿 2.46\n万元一吨。上\n期所库存 9.45\n万吨，一周减\n3,362 吨。进\n口每吨亏 3,414\n元，海外货进\n不来。",
         "撑价", "成本线、库\n存、检修撑。"),
        ("加工厂", RED, "开工不到五成五",
         "镀锌 53.16%，\n压铸 47.42%，\n氧化锌 52.48%。\n订单一停，机\n器、工人、租\n金都还在。",
         "硬撑", "原料涨只能\n吃，下游降\n只能忍。"),
        ("下游", TEAL, "订单不连续",
         "工地冬歇、积\n极年末收尾；\n拉链卫浴玩具\n消费弱；轮胎\n陶瓷饲料也在\n缩。",
         "偏冷", "不是没订单，\n是不连续。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
