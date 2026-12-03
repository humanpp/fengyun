# -*- coding: utf-8 -*-
"""
《贴牌食品出事，以后没人能说"不是我生产的"》配套图表

事实口径（《食品委托生产监督管理办法》，总局令第 113 号，2026-12-01 施行）：
  · 委托方须取得食品生产经营许可或进行仅销售预包装食品备案，具备监督受托方
    生产行为的能力，能正常履行食品安全主体责任。
  · 受托方须依法取得相应类别的食品生产许可，具备相应生产能力与食品安全保障能力。
  · 目的：杜绝「贴牌代工」中品牌方与生产方出事就「甩锅」。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "一瓶坚果的两个身份",
        "品牌方负责卖，代工厂负责产",
        source="来源：《食品委托生产监督管理办法》，2026-12-01 施行。",
        punch="责任容易在中间断掉，这是这个模式的天然弱点。",
        foot="说明：代工模式本身合法合规，本文不构成对代工产品的负面评价。")

    card(ax, 0.045, 0.470, 0.400, 0.200, NAVY, lw=1.3)
    ax.text(0.070, 0.628, "委托方（品牌方）", fontsize=8.4, color=NAVY,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.070, 0.570, "品牌 · 渠道 · 销售", fontsize=9.0, color=DARK,
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.520, "出事后说：是工厂生产的", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.545, 0.470, 0.400, 0.200, SLATE, lw=1.3)
    ax.text(0.570, 0.628, "受托方（代工厂）", fontsize=8.4, color=SLATE,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.570, 0.570, "生产 · 灌装 · 检测", fontsize=9.0, color=DARK,
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.520, "出事后说：配方是品牌给的", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.045, 0.300, 0.900, 0.135, LIGHT, face="white")
    ax.text(0.068, 0.400, "新办法要补的就是这条缝", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.358, "委托方必须具备「对受托方生产行为进行监督的能力」。",
            fontsize=8.0, color=RED, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.322, "这等于要求：贴牌不能只是「贴个标」。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图1_委托生产的结构")


def fig2():
    fig, ax = page(
        "两道门槛，各自要满足什么",
        "委托方要有监督能力，受托方要有资质",
        source="来源：《食品委托生产监督管理办法》原文口径。",
        punch="品牌方是第一责任人，这一点写得更清楚了。",
        foot="说明：「监督能力」的具体认定标准待配套细则明确。")

    columns(ax, [
        ("委托方", NAVY, "品牌方",
         "· 取得食品生产经营许可证\n　或进行仅销售预包装食品备案\n"
         "· 具备监督受托方生产的能力\n"
         "· 能正常履行食品安全主体责任",
         "变化", "过去「找个厂贴个牌就行」，\n现在得懂生产、能查厂。"),
        ("受托方", SLATE, "代工厂",
         "· 依法取得相应类别的\n　食品生产许可\n"
         "· 具备相应的生产能力\n"
         "· 具备食品安全保障能力",
         "变化", "资质不全、管理粗放的厂，\n会失去订单。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图2_双方的新义务")


def fig3():
    fig, ax = page(
        "成本会怎么变",
        "四项变化，方向一致",
        source="来源：基于办法条款的产业推演。",
        punch="靠「甩锅」省下来的成本，以后省不了了。",
        foot="说明：本图为影响面的定性推演，不构成对具体产品价格的预测。")

    flow(ax, [
        ("门槛提高", "小品牌要补\n监督能力", GRAY),
        ("工厂筛选", "选错也要担责\n更谨慎", SLATE),
        ("合规成本", "监督要人、要流程\n要检测", NAVY),
        ("集中度升", "中间层被挤掉\n强者更强", RED),
    ], y=0.590, x0=0.045, w=0.200, h=0.140, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "对消费者最实用的一条：看包装", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.412, "包装上会标注「委托方」和「受托方」（或「生产商」）的名称、地址、许可证编号。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "两个名字不同，就是代工产品——这不代表不好，但出问题时该找品牌方。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "品牌方是第一责任人。",
            fontsize=8.4, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图3_成本会怎么变")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
