# -*- coding: utf-8 -*-
"""《那些你从没听过、却做到全球第一的公司》配套图表

事实口径（工信部办公厅 2026 年通知，工信厅政法函〔2026〕590 号）：
  · 开展 2026 年制造业单项冠军企业遴选认定与复核评价。
  · 第七批（2022）、第八批（2024）等须复核，未提交复核申请将撤销认定。
  · 线上填报截止 2027-01-29。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "什么是「单项冠军」",
        "在一个很小的品类里，做到世界第一",
        source="来源：工信部《制造业单项冠军企业认定管理办法》。标准以原文为准。",
        punch="一个产业链的韧性，很大程度取决于这些「卡位」的企业。",
        foot="说明：本文未点名任何具体企业，举例为品类说明。")

    flow(ax, [
        ("窄", "只做一件事\n做几十年", NAVY),
        ("深", "细分领域\n技术积累远超同行", TEAL),
        ("稳", "客户换供应商\n意味着重新验证", SLATE),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "它们长什么样", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.412, "生产某种精密轴承的、做特定规格密封件的、专攻某类工业刀具的——",
            fontsize=7.7, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "名字普通消费者一个都不知道，产品可能在全球一半的高端设备里。",
            fontsize=7.7, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "短板往往不在整机，在零件。",
            fontsize=8.0, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_什么是单项冠军")


def fig2():
    fig, ax = page(
        "两个榜单，两种逻辑",
        "一个讲「大」，一个讲「专」",
        source="来源：基于公开政策的对比分析。",
        punch="过去更多强调做大，近几年做专的分量在上升。",
        foot="说明：本图为政策导向的对比，不代表两者的优劣。")

    columns(ax, [
        ("企业 500 强", SLATE, "讲规模",
         "· 按营业收入排序\n"
         "· 强调营收、资产规模\n"
         "· 参与全球竞争\n"
         "· 代表产业的「高度」",
         "逻辑", "做大。"),
        ("单项冠军", NAVY, "讲不可替代",
         "· 聚焦细分产品\n"
         "· 强调市场占有率与技术领先\n"
         "· 保证产业链安全\n"
         "· 代表产业的「厚度」",
         "逻辑", "做专。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图2_和大榜单的区别")


def fig3():
    fig, ax = page(
        "认定不是终身制",
        "复核机制，防止「拿一次就躺平」",
        source="来源：工信部办公厅 2026 年通知。",
        punch="这个机制很重要。",
        foot="事实来源：第七批（2022）、第八批（2024）等须复核；未提交将撤销认定。")

    rows = [
        ("政策支持", "技改、融资、用地等方面通常有倾斜。", NAVY),
        ("品牌背书", "客户选供应商时，这是一个信任凭证。", TEAL),
        ("产业链地位", "进入名单往往意味着在某环节有话语权。", SLATE),
        ("复核压力", "第七批、第八批须复核，未提交申请将被撤销认定。", RED),
    ]
    y = 0.700
    for name, note, color in rows:
        card(ax, 0.045, y - 0.090, 0.900, 0.100, color, lw=1.1)
        ax.text(0.070, y - 0.040, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.200, y - 0.040, note, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.112

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "很多单项冠军在二三线城市甚至县域——一家企业，能带动一个地方的配套产业。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_有什么用")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
