# -*- coding: utf-8 -*-
"""《江门前11月：印刷电路出口涨34.6%，家电出口跌13%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "江门外贸：一半是火，一半是冰",
        source="来源：江门广播电视台（2026-12-21，援引海关统计）。",
        punch="同一个江门，涨的和跌的差了四成七。",
        foot="说明：海关统计口径，前 11 个月，金额为人民币。")

    kpi_row(ax, [
        ("江门外贸", "1950.5亿", "前 11 月，+8.4%", NAVY),
        ("印刷电路出口", "107.6亿", "同比 +34.6%", RED),
        ("家电出口", "168.8亿", "同比 -13%", TEAL),
        ("加工贸易", "328.8亿", "同比 -8.2%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "一张出口清单里的两个江门", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("涨的", "印刷电路 +34.6%、摩托 +14.3%、高新技术 +16.4%"),
        ("跌的", "家电 -13%、纺织服装 -5.3%、加工贸易 -8.2%"),
        ("转的", "一般贸易 +12.2%、占 82.5%；加工贸易占比降到 16.9%"),
        ("撑的", "东盟 +28.3%、非洲 +22.3%、一带一路 +10.1%"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.116, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "五大出口商品",
        "江门前 11 个月出口规模",
        source="来源：江门广播电视台（2026-12-21，援引海关统计）。",
        punch="摩托第一，家电第二，印刷电路冲到第三。",
        foot="说明：单位亿元，海关统计口径；涨幅见上方标签。")

    vbars(ax, [
        ("摩托车\n（亿元）", 200.6, NAVY),
        ("家用电器\n（亿元）", 168.8, SLATE),
        ("印刷电路\n（亿元）", 107.6, RED),
        ("纺织服装\n（亿元）", 77.3, TEAL),
        ("船舶\n（亿元）", 63.7, GRAY),
    ], x0=0.115, base_y=0.385, max_h=0.275, width=0.110, gap=0.065,
        scale=220.0, label_size=7.8, value_size=10.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "摩托 +14.3%、家电 -13%、印刷电路 +34.6%、纺服 -5.3%、船舶 +1.4%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "五项合计占全市出口 36.7%；印刷电路增速比整体出口高 25 个点以上。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_五大出口商品")


def fig3():
    fig, ax = page(
        "三层账",
        "江门外贸的换挡",
        source="来源：公开数据与报道整理。",
        punch="涨的那几块，才是明天。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("涨的一头", NAVY, "新动能",
         "印刷电路\n107.6 亿，\n+34.6%；高\n新技术 +16.4%；\n摩托 200.6 亿，\n+14.3%。机\n电占出口\n72.8%。",
         "吃订单", "电子与算力\n需求拉动。"),
        ("跌的一头", RED, "老路子",
         "家电 168.8 亿，\n-13%；纺织服\n装 77.3 亿，\n-5.3%；加工贸\n易 328.8 亿，\n-8.2%。靠代\n工的老模式\n在缩。",
         "承压", "全国家电还\n在涨，江门\n掉了队。"),
        ("市场结构", TEAL, "多元化",
         "东盟 +28.3%、\n非洲 +22.3%、\n欧盟 +9.4%；\n一带一路\n933 亿、+10.1%。\n一般贸易占\n82.5%。",
         "换挡", "从代工供货\n转向自主出\n口与品牌。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
