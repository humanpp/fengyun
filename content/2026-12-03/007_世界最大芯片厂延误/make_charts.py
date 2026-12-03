# -*- coding: utf-8 -*-
"""《世界最大的芯片厂，进度延误了》配套图表

事实口径（陆家嘴财经早餐 2026-12-03 引述知情人士）：
  · 马斯克推动的 Terafab 芯片厂进度出现延误迹象。
  · 特斯拉已与英特尔洽谈，考虑由英特尔代工生产其 AI 芯片。
  · Terafab 团队已接收英特尔 14A 制程资料，借英特尔工程师评估设备。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "两条消息，要连起来读",
        "从「自己建」到「找现成产线」",
        source="来源：陆家嘴财经早餐 2026-12-03 引述知情人士。未获当事方确认。",
        punch="这不是放弃，但方向变了。",
        foot="事实来源：Terafab 进度出现延误迹象；特斯拉与英特尔洽谈代工，"
             "团队已接收 14A 制程资料。")

    flow(ax, [
        ("原计划", "自建世界最大\n芯片厂 Terafab", GRAY),
        ("出现延误", "进度受阻\n原因未披露", SLATE),
        ("转向合作", "与英特尔洽谈\n由它代工", NAVY),
        ("已到哪步", "接收 14A 资料\n借工程师评估设备", RED),
    ], y=0.590, x0=0.045, w=0.209, h=0.140, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "建晶圆厂难在四处", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("钱", "先进制程晶圆厂投资百亿美元级，且设备要持续更新。"),
        ("时间", "选址到量产爬坡通常三到五年，良率爬坡更久。"),
        ("人", "大量受过专门训练的工程师，全球都紧缺。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=8.0, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.110, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图1_两条消息")


def fig2():
    fig, ax = page(
        "为什么找英特尔",
        "一笔双向需要的交易",
        source="来源：基于公开报道的产业分析。",
        punch="一个有设计没产能，一个有产能缺客户。",
        foot="说明：本图为动机分析，不代表交易已达成。")

    columns(ax, [
        ("特斯拉需要", NAVY, "现成产能",
         "· 不用等三五年建厂\n"
         "· 不用从零建立工艺体系\n"
         "· 英特尔产线主要在美国\n"
         "· 契合「本土制造」的政策诉求",
         "痛点", "自建周期太长，\n而芯片需求在等。"),
        ("英特尔需要", TEAL, "外部大客户",
         "· 代工业务一直缺大客户\n"
         "· 特斯拉是重要的验证机会\n"
         "· 有客户才有「练习量」\n"
         "· 对争取政策支持有帮助",
         "痛点", "没有客户，\n先进制程就无法摊薄。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图2_为什么找英特尔")


def fig3():
    fig, ax = page(
        "垂直整合的边界",
        "设计和制造，是两种能力",
        source="来源：基于产业规律的分析。",
        punch="一家只为自己造芯片的厂，很难追上专门给别人造芯片的厂。",
        foot="说明：本图为模式对比，不针对任何具体企业。")

    rows = [
        ("设计可以自己做", "迭代快、协同好、成本可控——垂直整合在这一层有效。", NAVY),
        ("制造要靠练习量", "台积电、三星的工艺优势，是给几百个客户造几亿颗芯片喂出来的。", TEAL),
        ("只为自己造不够", "拿不到足够的量产反馈，工艺就难优化。", SLATE),
        ("所以 Fabless 成主流", "把设计与制造分开，各自规模最大化。", RED),
    ]
    y = 0.700
    for name, note, color in rows:
        card(ax, 0.045, y - 0.084, 0.900, 0.094, color, lw=1.1)
        ax.text(0.070, y - 0.040, name, fontsize=8.2, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.255, y - 0.040, note, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.116

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "Terafab 的延误，某种程度上是在验证这条规律。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_垂直整合的边界")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
