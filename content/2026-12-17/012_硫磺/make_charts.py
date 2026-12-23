# -*- coding: utf-8 -*-
"""《硫磺从 3661 涨到 11600：不是缺硫，是炼厂不开工》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "供给断了，需求多了",
        "2026 年硫磺的四个数",
        source="来源：央视财经（2026-10-30）、中国新闻网（2026-10-30）、行业公开资料。",
        punch="价格涨 210%，你也没法多产 210% 的硫磺。",
        foot="说明：价格为国内现货报价口径；进口与国产为 1—9 月同比。")

    kpi_row(ax, [
        ("最高价", "11,600 元/吨", "年初 3,661，涨超 210%", RED),
        ("进口量", "−62%", "1—9 月仅 306 万吨", NAVY),
        ("对外依存度", "约 50%", "长期靠进口补", SLATE),
        ("磷肥用量", "占 52%", "最大下游", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么供给弹性等于零", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("来源", "炼油副产约 65%、天然气净化约 28%，几乎没有硫矿"),
        ("进口", "中东占全球产量 30%、贸易量 45%，海峡一堵就断"),
        ("国产", "1—9 月 770 万吨，同比 −11.9%，炼油副产增量见顶"),
        ("库存", "镇江港库存 20 万吨，同比 −79.4%，缓冲极薄"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "一条链往下传",
        "硫磺涨完，硫酸和磷酸铁跟着涨",
        source="来源：中国新闻网（2026-10-30）。",
        punch="每个环节都在说同一句话：传不下去。",
        foot="说明：磷酸铁为年初与 2026 年报价，硫磺为年内高点，单位万元/吨。")

    vbars(ax, [
        ("磷酸铁年初\n（万元/吨）", 1.0, SLATE),
        ("磷酸铁现在\n（万元/吨）", 1.6, RED),
        ("硫磺阶段高点\n（万元/吨）", 1.16, NAVY),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.135, gap=0.100,
        scale=1.8, label_size=7.8, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "硫酸采购价 1—9 月同比涨一倍以上，磷酸铁从不足 1 万涨到约 1.6 万", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位均为万元/吨，柱高按 1.8 归一；时间段不同仅作量级对照。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_从硫磺到磷酸铁")


def fig3():
    fig, ax = page(
        "下游三种命运",
        "刚需、成本、筹码",
        source="来源：公开报道与行业访谈整理。",
        punch="同一件东西，对一个人是成本，对另一个人是筹码。",
        foot="说明：为结构性描述，不代表具体企业收益。")

    columns(ax, [
        ("磷肥", NAVY, "刚需，但传不动",
         "占硫磺需求\n约 52%。\n\n春耕要用肥，\n需求不会消失。\n\n但成本一涨，\n\n利润就被挤掉\n一段。",
         "处境", "不买不行，\n涨价难传。"),
        ("钛白粉", RED, "吃硫酸的大户",
         "同样依赖硫酸，\n\n成本同步抬升。\n\n行业开工偏弱，\n\n成本传导不畅。\n\n副产硫酸亚铁\n\n可转磷酸铁。",
         "出路", "把副产\n变成产品。"),
        ("冶炼酸", TEAL, "副产变成筹码",
         "铜冶炼副产\n硫酸，是炼铜的\n副产品。\n\n硫酸越贵，\n\n这份副产越值钱。\n\n甚至出现\n以酸换铜。",
         "反差", "别人的成本，\n自己的筹码。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三种命运")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
