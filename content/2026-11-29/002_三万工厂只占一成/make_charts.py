# -*- coding: utf-8 -*-
"""
《3 万个新建工厂，数据中心只占一成》配套图表

事实口径（《财富》2026-11-28，西门子自动化负责人乌贾瓦尔·库马尔）：
  · 美洲近几个月宣布约 3 万个新建工业项目，未来三年授标。
  · 其中只有约 3000 个是数据中心和芯片厂。
  · 食品饮料等传统工厂是最大类别。
  · 旁证：2026 年 1—10 月全国社会物流总额 312.4 万亿元、同比 +4.8%。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, hbars, flow, columns)


def fig1():
    fig, ax = page(
        "3 万个工厂，数据中心只占一成",
        "美洲近几个月宣布的新建工业项目（按项目数）",
        source="来源：《财富》2026-11-28 刊载的西门子自动化负责人表述。"
               "统计口径未完整披露，为量级引用。",
        punch="我们感知里的八成是 AI，真实的九成是传统工厂。",
        foot="事实来源：约 3 万个新建工业项目中，约 3000 个为数据中心和芯片厂"
             "（西门子自动化负责人，据《财富》2026-11-28）。")

    hbars(ax, [
        ("其他工业项目", 27000, NAVY),
        ("数据中心与芯片厂", 3000, RED),
    ], x_right=0.760, y_top=0.650, step=0.130, bar_h=0.080,
        value_fmt="{:,.0f} 个", label_size=9.0, value_size=10.5, scale=27000)

    card(ax, 0.045, 0.300, 0.900, 0.165, LIGHT, face="white")
    ax.text(0.068, 0.435, "换个读法", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.415, 0.415], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.378, "数据中心与芯片厂约占十分之一，其余是食品饮料、机械、化工、汽车零部件。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.338, "AI 是这一轮建厂潮里的一条线，不是主线。",
            fontsize=8.4, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_三万与三千")


def fig2():
    fig, ax = page(
        "为什么印象会偏",
        "不是媒体撒谎，是注意力分布的问题",
        source="来源：基于公开信息传播特征的归纳。",
        punch="容易想起来的，被误认为更常见。",
        foot="说明：本图为认知偏差的机制说明，不含统计数据。")

    flow(ax, [
        ("故事性更强", "有数字、有企业\n容易成稿", GRAY),
        ("资本更关注", "牵动股价与融资\n天然占版面", SLATE),
        ("信源同质化", "大家转同几条\n印象被放大", TEAL),
        ("感知被放大", "以为八成是 AI", RED),
    ], y=0.590, x0=0.045, w=0.200, h=0.135, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "那 27000 个工厂，动力从哪来", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("供应链重构", "效率优先转向效率＋安全，近岸外包与多区域布局要新厂。"),
        ("设备更新", "十几二十年的设备到周期，更新往往伴随产线改造。"),
        ("自动化替代", "少人化产线对厂房要求不同，老厂房改不动只能新建。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.4, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_为什么印象会偏")


def fig3():
    fig, ax = page(
        "三类新工厂，三种影响",
        "对地方经济与就业的作用完全不同",
        source="来源：基于公开信息的机制分析。",
        punch="从就业数量看，传统工厂仍然是主力。",
        foot="说明：本图为定性归纳，不含具体项目的就业与投资数据。")

    columns(ax, [
        ("数据中心", RED, "电力和土地为主",
         "· 单体投资大，用电量极高\n"
         "· 直接就业岗位有限，以运维为主\n"
         "· 对配套产业链带动较弱\n"
         "· 受算力政策与电价影响大",
         "对地方", "税收与能耗指标看得见，\n就业带动有限。"),
        ("传统制造工厂", NAVY, "就业与配套为主",
         "· 单体投资中等，用人多\n"
         "· 带动上下游配套企业聚集\n"
         "· 对物流、能源、职教需求明显\n"
         "· 受订单与成本影响大",
         "对地方", "就业与产业链带动强，\n但周期波动更明显。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图3_三类新工厂")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
