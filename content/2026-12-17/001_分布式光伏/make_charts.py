# -*- coding: utf-8 -*-
"""《分布式光伏卡在 85%：不是没屋顶，是电送不出去》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "三条线，三种代价",
        "反向负载率超过 85%，就叫红区",
        source="来源：湘西州、岳阳市 2026 年分布式光伏可开放容量公告；DL/T 2041—2025。",
        punch="额度不是按屋顶给的，是按那台变压器剩多少算的。",
        foot="说明：为湖南执行口径；各省细则略有差异，具体项目以供电公司答复为准。")

    kpi_row(ax, [
        ("绿色线", "< 60%", "可即报即接", TEAL),
        ("红色线", "≥ 85%", "承载力受限", RED),
        ("红区配储", "15% / 2h", "按装机容量配", NAVY),
        ("湘西全州", "2.2014 万千瓦", "8 个区县一季合计", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "四台变压器，轮流卡住同一个县", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("台区", "10 千伏公共变压器容量 × 80% ÷ 出力系数"),
        ("往上", "35 千伏、110 千伏、220 千伏逐级再算一遍"),
        ("规则", "下级服从上级：上面满了，下面有空间也用不了"),
        ("算法", "最大反向负载率减去已并网、已备案未并网的"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_三色分区")


def fig2():
    fig, ax = page(
        "可开放容量",
        "一个季度，一个县一千多千瓦",
        source="来源：湘西州发改委 2026 年第四季度公告（单位：万千瓦）。",
        punch="古丈县 0.1147 万千瓦，按每户 10 千瓦算，只够 114 户。",
        foot="说明：为县区级剩余可开放容量，未扣除已备案未并网部分时口径可能更小。")

    vbars(ax, [
        ("吉首市\n（万千瓦）", 0.529, NAVY),
        ("泸溪县\n（万千瓦）", 0.3451, TEAL),
        ("古丈县\n（万千瓦）", 0.1147, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=0.62, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "吉首市的额度与古丈县相差 4.6 倍，同属一个州、同一个季度", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条同为县区级剩余可开放容量，单位万千瓦；立柱高度按 0.62 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三个县的额度")


def fig3():
    fig, ax = page(
        "三类人，各看一个数",
        "屋顶的面积，不再是额度",
        source="来源：公开规则与各地公告整理。",
        punch="同一块屋顶，在绿色台区和红色台区，是两个价。",
        foot="说明：为一般经验总结，不代表具体项目测算。")

    columns(ax, [
        ("要装的人", NAVY, "先问两台数",
         "变压器容量多少，\n\n现在的反向负载率\n是多少。\n\n两个数出来，\n\n才知道能不能接。",
         "顺序", "先查台区，\n再谈屋顶。"),
        ("做工程的人", RED, "报价加一项",
         "红区要配\n\n15%、2 小时储。\n\n按 0.6 元/瓦时\n粗算，百千瓦\n多出近 1.8 万元。",
         "风险", "漏了这项，\n接单即亏。"),
        ("有屋顶的人", TEAL, "看剩余额度",
         "县里一个季度\n\n只剩 2.2 万千瓦。\n\n先排队的人，\n\n把额度用完了，\n后面就没了。",
         "结论", "额度比屋顶\n更稀缺。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三类人")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
