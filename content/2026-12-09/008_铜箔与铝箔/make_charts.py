# -*- coding: utf-8 -*-
"""《同一台电池里的两种箔，一个在涨一个在跌》配套图表

事实口径：
  · 12-07：4.5um 铜箔 131500（+1000）；12um 铝箔 37710（-450）。
  · 铜箔涨因 HVLP/覆铜板需求；铝箔跌因锂电排产 -17.6%。
  · 铝箔加工费：12/13/15μm 分别 1.6/1.45/1.35 万元/吨；龙头市占约 38%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "同一周，两个方向",
        "两种集流体的价格与需求",
        source="来源：长江有色金属网 2026-12-07；中信建投 2026-12。",
        punch="一个多了买家，一个只有一个买家。",
        foot="说明：价格为单日现货口径，本文讨论周度方向而非单日涨跌。")

    columns(ax, [
        ("铜箔", RED, "4.5um 13.15 万元/吨",
         "· 三个规格同步上涨\n"
         "· 6um、8um 各涨 900 元\n"
         "· 多了 AI 覆铜板买家\n"
         "· HVLP 铜箔需求上行\n"
         "· 电池排产却在下降",
         "关键", "不是电池变好\n是产能被\n另一个行业买走"),
        ("铝箔", NAVY, "12um 3.77 万元/吨",
         "· 四个规格齐跌 450 元\n"
         "· 下游几乎全是电池\n"
         "· 12 月排产环比 -17.6%\n"
         "· 原料占成本 86%\n"
         "· 铝价一跌箔价跟跌",
         "关键", "加工费在涨\n但被原料\n下跌吃掉"),
    ], y=0.300, h=0.420, x0=0.045, gap=0.030, w=0.440)

    save(fig, "图1_两种箔")


def fig2():
    fig, ax = page(
        "铜箔的两个买家",
        "产能怎么被重新分配",
        source="来源：长江有色金属网 2026-12-07。",
        punch="电池需求在退，铜箔却在涨——说明涨价来自另一个买家。",
        foot="说明：铜箔产线可在锂电与 PCB 品类间调整，但需改工艺与表面处理。")

    flow(ax, [
        ("铜箔产能", "一条产线\n两边共用", GRAY),
        ("锂电铜箔", "电池排产\n环比 -17.6%", NAVY),
        ("PCB 铜箔", "AI 服务器\n高速板要 HVLP", RED),
        ("往高处走", "价格更好\n产能倾斜", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "为什么高端铜箔这么抢手", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("趋肤效应", "高频信号集中在导体表面，表面越粗糙，损耗越大。"),
        ("HVLP 铜箔", "超低轮廓，表面粗糙度极低，专为高速信号设计。"),
        ("覆铜板三主材", "铜箔、电子布、电子树脂，缺一样做不出来。"),
        ("供给被抽走", "同样产能做高端，锂电铜箔的份额就被挤掉一块。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_铜箔的两个买家")


def fig3():
    fig, ax = page(
        "铝箔的加工费在涨",
        "锂电池铝箔加工费（万元/吨）",
        source="来源：中信建投研报，经研报速递 2026-12 引述。",
        punch="箔价跌，加工费涨——看盈利要看加工费，不看价格。",
        foot="说明：为行业统计区间，不同客户与订单量差异明显。")

    hbars(ax, [
        ("12 微米", 1.60, RED),
        ("13 微米", 1.45, NAVY),
        ("15 微米", 1.35, TEAL),
    ], x_right=0.760, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{:.2f}", label_size=9.0, value_size=11.0, scale=1.60)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "越薄越贵，也越难做", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("今年累计", "12 微米加工费涨 1500 元/吨，13 与 15 微米各涨 1000 元。"),
        ("格局集中", "龙头市占约 38%，是锂电中游里最集中的环节之一。"),
        ("供需", "2026—2027 年产能利用率从 85% 升到 87%—92%。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.156, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_铝箔加工费")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
