# -*- coding: utf-8 -*-
"""
《网购页面上，以后要写清"执行标准"》配套图表

事实口径（《网络销售重点工业产品质量安全监督管理规定》，2026-12-01 施行）：
  · 商家应在销售页面展示：产品名称、规格型号、执行标准编号、必要警示说明、
    生产者名称与地址。
  · 建立进货查验与进销记录；展示生产许可证、CCC 证书、检验报告；履行协助召回义务。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "页面上要写的五项",
        "其中「执行标准编号」是最值得看的一项",
        source="来源：《网络销售重点工业产品质量安全监督管理规定》，2026-12-01 施行。",
        punch="没有这个编号，你连「它承诺了什么」都不知道。",
        foot="事实来源：需展示产品名称、规格型号、执行标准编号、必要警示说明、"
             "生产者名称与地址。")

    rows = [
        ("产品名称", "它是什么", SLATE),
        ("规格型号", "哪一款", SLATE),
        ("执行标准编号", "按什么标准做的", RED),
        ("警示说明", "有什么风险要提示", SLATE),
        ("生产者信息", "名称与地址，找谁负责", SLATE),
    ]
    y = 0.680
    for name, note, color in rows:
        card(ax, 0.045, y - 0.062, 0.900, 0.070, color,
             lw=1.4 if color == RED else 0.9)
        ax.text(0.070, y - 0.027, name, fontsize=8.6, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.320, y - 0.027, note, fontsize=7.6, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.082

    card(ax, 0.045, 0.185, 0.900, 0.080, LIGHT, face=PALE)
    ax.text(0.068, 0.243, "过去很多店铺只写「符合国家标准」——这句话无法核验，",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.207, "因为国家标准有成千上万份。新规要求写具体编号。",
            fontsize=7.8, color=DARK, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_要展示的五项")


def fig2():
    fig, ax = page(
        "几个前缀，认识就够用",
        "看标准编号，先看开头两个字母",
        source="来源：国家标准体系的通行分类。具体适用性以标准全文为准。",
        punch="涉及安全的，看有没有 GB（强制性）。",
        foot="说明：企业标准的实际水平可能高于或低于国标，不能仅凭前缀判断优劣。")

    rows = [
        ("GB", "强制性国家标准", "底线要求，必须达到", RED),
        ("GB/T", "推荐性国家标准", "可自愿采用，采用即须符合", NAVY),
        ("QB/T、JB/T", "行业标准", "轻工、机械等行业制定", SLATE),
        ("Q/ 开头", "企业标准", "企业自定，通常不低于国标", TEAL),
    ]
    y = 0.670
    for code, name, note, color in rows:
        card(ax, 0.045, y - 0.086, 0.900, 0.096, color, lw=1.1)
        ax.text(0.070, y - 0.040, code, fontsize=11.0, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.265, y - 0.040, name, fontsize=8.2, color=DARK,
                ha="left", va="center", zorder=7)
        ax.text(0.520, y - 0.040, note, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.100

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "适用范围：实施生产许可、强制性认证（CCC）管理的产品，",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.185, "以及涉及人身健康与财产安全、有强制性国标要求的产品。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_标准编号怎么读")


def fig3():
    fig, ax = page(
        "三方各自的变化",
        "商家要多交材料，消费者多看一眼",
        source="来源：基于规定条款的影响推演。",
        punch="把「符合标准」从形容词，变成了可以查证的编号。",
        foot="说明：本图为影响面的定性分析，不构成购物建议。")

    flow(ax, [
        ("商家", "要拿齐资质\n核对标准编号", SLATE),
        ("平台", "要建核验机制\n不能只让商家自填", NAVY),
        ("消费者", "扫一眼标准栏\n有没有具体编号", TEAL),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "谁受影响最大", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("无货源店", "没有稳定供应链，拿不到完整资质材料。"),
        ("白牌商品", "缺生产许可证、缺检测报告，上架会变难。"),
        ("正规品牌", "资料本来就齐全，反而成了优势。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.4, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_三方的影响")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
