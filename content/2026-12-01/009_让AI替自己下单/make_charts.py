# -*- coding: utf-8 -*-
"""
《美国人今年黑五，让 AI 替自己下单》配套图表

事实口径（华尔街见闻 2026-12-01）：
  · 万事达卡数据：剔除汽车汽油后黑五零售额同比 +5.8%（四年最大增幅）。
  · 线上 +13.3%；线下 +3.8%（2022 年来最强）。
  · AI 代理首次参与购物，入口或从搜索与电商平台向 AI 助手迁移。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "三个增速，两种渠道",
        "美国黑五零售的初步数据",
        source="来源：万事达卡数据，经华尔街见闻 2026-12-01 报道。为初步统计，后续可能修正。",
        punch="「消费降级」这个判断，至少在黑五这个节点上不成立。",
        foot="事实来源：整体 +5.8%（剔除汽车汽油）、线上 +13.3%、线下 +3.8%。")

    kpi_row(ax, [
        ("整体零售", "+5.8%", "剔除汽车与汽油", NAVY),
        ("线上", "+13.3%", "增速远超线下", RED),
        ("线下", "+3.8%", "2022 年来最强", SLATE),
    ], x0=0.045, y=0.575, w_each=0.283, h=0.145, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.190, LIGHT, face="white")
    ax.text(0.068, 0.462, "怎么解释「体感差、数据好」", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.442, 0.442], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("促销更狠", "零售商抢份额，折扣给得比往年大。价格下来，量上去。"),
        ("渠道迁移", "线上增速是线下的三倍多，消费者往更便宜方便的地方走。"),
        ("消费分化", "必需品精打细算，有仪式感的消费该买还是买。"),
    ]
    y = 0.405
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图1_三个增速")


def fig2():
    fig, ax = page(
        "入口在迁移",
        "从「搜索框」到「对话框」",
        source="来源：基于公开报道的机制分析。AI 代理渗透率尚无量化数据。",
        punch="入口一变，钱的分法就会变。",
        foot="说明：本图为路径变化的示意，AI 代理目前规模尚小。")

    columns(ax, [
        ("过去", GRAY, "搜索 → 比价 → 下单",
         "· 入口在搜索引擎和电商平台\n"
         "· 广告靠关键词竞价\n"
         "· 首页推荐位决定曝光\n"
         "· 品牌靠话术与氛围影响决策",
         "商业模式", "谁买到流量位，\n谁就卖得好。"),
        ("现在", NAVY, "对话 → 筛选 → 下单",
         "· 告诉 AI「买什么、预算多少」\n"
         "· 它替你比价、筛选、下单\n"
         "· 不看人情、不看首页推荐\n"
         "· 品牌溢价被重新定义",
         "商业模式", "谁的产品参数与价格\n站得住，谁就被选中。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图2_入口在迁移")


def fig3():
    fig, ax = page(
        "对中国的三个不同点",
        "趋势一样，路径未必一样",
        source="来源：基于公开信息的对比分析。",
        punch="美国的 AI 代理购物，不一定能直接复制到中国。",
        foot="说明：本图为市场差异的定性分析，不含渗透率数据。")

    flow(ax, [
        ("生态不同", "中国电商集中在\n少数超级 App", SLATE),
        ("价格更敏感", "AI 比价价值更直接\n商家应对也更熟练", NAVY),
        ("直播是变量", "「人」的因素占比高\nAI 能否替代未知", TEAL),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "对普通人的三层影响", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("比价更容易", "价格、参数、评价都摆平，冲动消费更难。"),
        ("话术会失效", "靠详情页文案、靠主播情绪的打法，在 AI 面前不管用。"),
        ("偏好更值钱", "AI 要知道你喜欢什么才能替你选，这部分数据会成为争议点。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_对中国的参照")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
