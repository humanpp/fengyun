# -*- coding: utf-8 -*-
"""《铜价9.7万一吨，6微米铜箔加工费才2万，谁在赚》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "四个数",
        "铜箔的账：铜是过手，加工费才是收入",
        source="来源：长江有色金属网现货报价（2026-12-22/23）。",
        punch="铜涨 9.7 万，加工费一个月纹丝不动。",
        foot="说明：价格与加工费均为公开市场区间，中值为区间中点。")

    kpi_row(ax, [
        ("长江现货 1 号铜", "9.75 万元/吨", "12 月 23 日报价", NAVY),
        ("8 微米锂电铜箔", "11.56 万元/吨", "含铜价 + 加工费", TEAL),
        ("6 微米加工费", "2.05 万元/吨", "区间 1.9—2.2 万元", RED),
        ("4.5 微米加工费", "3.15 万元/吨", "区间 2.8—3.5 万元", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么加工费涨不动", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("铜价透明", "铜有期货、有现货指数，没人能在铜价里加价"),
        ("产能不缺", "前几年扩产猛，8 微米、6 微米产能充裕"),
        ("客户集中", "电池厂年度议价，压价能力强"),
        ("满产逻辑", "停一天折旧电费照付，薄利也要把线开满"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "价格对照",
        "铜价与三档加工费（万元/吨）",
        source="来源：长江有色金属网（2026-12-22/23）。",
        punch="薄一微米，加工费贵五成；铜涨，它不跟。",
        foot="说明：加工费取区间中值，与上月均价基本持平。")

    hbars(ax, [
        ("长江现货 1 号铜", 9.75, SLATE),
        ("4.5 微米加工费", 3.15, NAVY),
        ("6 微米加工费", 2.05, TEAL),
        ("8 微米加工费", 1.75, RED),
    ], x_right=0.850, y_top=0.740, step=0.076, bar_h=0.058,
        scale=10.2, value_fmt="{:.2f}", label_size=8.2, value_size=8.6)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.417, "三档加工费对的是什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    rows = [
        ("8 微米", "1.6—1.9 万元/吨，产能过剩，电池厂压价先压它"),
        ("6 微米", "1.9—2.2 万元/吨，储能与动力主流，量最大也最卷"),
        ("4.5 微米", "2.8—3.5 万元/吨，薄、难、验证久，有溢价"),
    ]
    y = 0.372
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.6, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.036

    save(fig, "图2_加工费与铜价")


def fig3():
    fig, ax = page(
        "三层账",
        "铜、铜箔、电池：钱在哪一层留下",
        source="来源：长江有色金属网（2026-12-22/23）、公开行业资料。",
        punch="铜箔赚的是手艺钱，不是铜的钱。",
        foot="说明：为成本结构描述，不构成成本核算。")

    columns(ax, [
        ("铜矿与电解铜", NAVY, "过手价",
         "长江现货 1 号铜\n97,485 元/吨；\n铜价公开、有期货；\n铜箔厂按市价买铜，\n铜涨了报价跟着\n涨，但涨的部分\n不是自己的。",
         "转手", "铜价波动是\n库存风险。"),
        ("铜箔厂", RED, "赚加工费",
         "8 微米加工费\n1.6—1.9 万，6 微\n米 1.9—2.2 万，\n4.5 微米 2.8—\n3.5 万；扣电费、\n折旧、良率、财务\n成本后才是利润。",
         "手艺", "越薄越贵，越\n薄越难。"),
        ("电池厂", TEAL, "压加工费",
         "12 月方形磷酸铁锂\n电芯均价约 0.35\n元/瓦时、三元约\n0.47 元/瓦时；电\n芯价格低，铜箔加\n工费就抬不上去。",
         "压价", "电芯便宜，材\n料先让利。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
