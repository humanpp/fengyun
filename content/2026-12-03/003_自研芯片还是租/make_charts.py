# -*- coding: utf-8 -*-
"""《300 兆瓦的自研芯片，和一份数百亿的租约》配套图表

事实口径（陆家嘴财经早餐 2026-12-03 引述）：
  · OpenAI 洽谈在软银 SB Energy 德州园区部署约 300 兆瓦自研推理芯片 Jalapeno，
    与博通合作设计。
  · Meta 接近与 Crux AI 达成数百亿美元芯片租赁协议，同时接近与谷歌云达成数百亿算力协议。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "同一个问题，两种解法",
        "一家自己造，一家外面租",
        source="来源：陆家嘴财经早餐 2026-12-03。均为洽谈或接近达成，未签约。",
        punch="前者投入大但上限高，后者灵活但受制于人。",
        foot="事实来源：OpenAI 洽谈部署约 300 兆瓦自研推理芯片（与博通合作设计）；"
             "Meta 接近达成数百亿美元芯片租赁与算力协议。")

    columns(ax, [
        ("OpenAI：自研", NAVY, "垂直整合",
         "· 约 300 兆瓦推理芯片 Jalapeno\n"
         "· 与博通合作设计\n"
         "· 部署在软银 SB Energy 德州园区\n"
         "· 目标是降推理成本、拿定价权",
         "风险", "软件生态要搬家，\n迭代速度要跟上。"),
        ("Meta：外租", TEAL, "多点采购",
         "· 接近与 Crux AI 达成芯片租赁\n"
         "· 交易价值预计数百亿美元\n"
         "· 同时接近与谷歌云敲定算力协议\n"
         "· 保留自有采购渠道",
         "风险", "价格与产能被动，\n但不用承担研发沉没成本。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图1_两条路")


def fig2():
    fig, ax = page(
        "为什么要自研",
        "一半是成本账，一半是谈判筹码",
        source="来源：基于公开信息的产业分析。",
        punch="推理是每天每时都在发生的，成本降 10% 就是巨大的利润差异。",
        foot="说明：本文关于「300 兆瓦相当于三分之一座核电机组」为量级类比，非精确换算。")

    flow(ax, [
        ("成本", "量大时定制芯片\n单位成本低于 GPU", NAVY),
        ("供应", "高端 GPU 紧缺\n什么时候拿到不由自己", TEAL),
        ("定价权", "能自己造\n议价能力就变了", RED),
    ], y=0.590, x0=0.045, w=0.260, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "但自研有三道坎", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("软件生态", "CUDA 十几年的积累，换芯片等于整个技术栈搬家。"),
        ("迭代速度", "对手每年出新架构，两年才迭代一次就会被拉开。"),
        ("量的问题", "设计费流片费固定，量不够，成本优势体现不出来。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_为什么自研")


def fig3():
    fig, ax = page(
        "四方博弈",
        "谁在卖算力，谁在造算力",
        source="来源：基于公开信息的格局梳理。",
        punch="客户越强，越有动力自研。",
        foot="说明：本图为市场角色的归纳，不构成对任何企业的评价。")

    rows = [
        ("英伟达", "卖通用 GPU，靠性能与生态占主导；挑战是客户越强越想自研。", NAVY),
        ("云厂商", "亚马逊 Trainium、谷歌 TPU，自研自用，也在尝试对外销售。", TEAL),
        ("模型公司", "量足够大就自研，量不够只能外购或租用。", SLATE),
        ("算力租赁商", "把芯片租出去，赚资金与运营的钱。", RED),
    ]
    y = 0.700
    for name, note, color in rows:
        card(ax, 0.045, y - 0.084, 0.900, 0.094, color, lw=1.1)
        ax.text(0.070, y - 0.040, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.230, y - 0.040, note, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.116

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "如果自研大规模成功，GPU 的定价权会被削弱；如果自研折戟，英伟达会更稳。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_四方博弈")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
