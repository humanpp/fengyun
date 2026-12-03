# -*- coding: utf-8 -*-
"""
《农业产量涨了 62%，生产率增速却是 60 年最低》配套图表

事实口径（联合国粮农组织《2026 年世界粮食与农业状况》报告，2026-12-02）：
  · 2000—2024 全球农业产量 +62%，土地使用 -2%；贸易额增至约 2 万亿美元。
  · 农业生产率年增速 <0.5%，60 年来最低。
  · 79% 钾肥产量来自四国；近 2/3 农化销售额、约一半种子销售额集中于四家企业。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "产量涨了六成，效率却停住了",
        "2000—2024 年的两个方向",
        source="来源：联合国粮农组织《2026 年世界粮食与农业状况》，2026-12-02 发布。",
        punch="过去那套「靠投入换产量」的路子，快走到头了。",
        foot="事实来源：农业产量 +62%、土地使用 -2%；生产率年增速跌破 0.5%，60 年最低。")

    card(ax, 0.045, 0.470, 0.400, 0.200, TEAL, lw=1.3)
    ax.text(0.070, 0.628, "农业产量（25 年）", fontsize=8.4, color=TEAL,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.070, 0.570, "+62%", fontsize=28.0, color=TEAL, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.505, "同期土地使用 -2%", fontsize=7.6, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.545, 0.470, 0.400, 0.200, RED, lw=1.3)
    ax.text(0.570, 0.628, "生产率年增速", fontsize=8.4, color=RED,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.570, 0.570, "<0.5%", fontsize=26.0, color=RED, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.505, "60 年来最低", fontsize=7.6, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.045, 0.300, 0.900, 0.135, LIGHT, face="white")
    ax.text(0.068, 0.400, "两个词不是一回事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.358, "产量＝一共收了多少，可靠多种地、多施肥、提单产；生产率＝单位投入产出多少，衡量的是效率。",
            fontsize=7.4, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.320, "地更少、产更多，说明靠的是提单产——而这套办法的边际效应正在递减。",
            fontsize=7.6, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_两个数字")


def fig2():
    fig, ax = page(
        "三个原因，一条最要命",
        "前两条是外部冲击，第三条是内部失血",
        source="来源：粮农组织报告归因。",
        punch="公共科研减少影响的是十年、二十年后的能力。",
        foot="说明：本图为报告归因的归纳，不含各国科研投入的具体数据。")

    rows = [
        ("气候变化", "气温升高、降水紊乱、极端天气频发，直接影响单产与稳定性。", SLATE),
        ("新发病虫害", "与气候变暖、贸易全球化相关，往往没有现成防治方案。", NAVY),
        ("公共科研资金减少", "绿色革命的良种与化肥技术背后都是公共科研，投入减少则长期动力变弱。", RED),
    ]
    y = 0.690
    for name, note, color in rows:
        card(ax, 0.045, y - 0.110, 0.900, 0.122, color, lw=1.2)
        ax.text(0.070, y - 0.045, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.230, y - 0.045, note, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.125

    card(ax, 0.045, 0.230, 0.900, 0.080, LIGHT, face=PALE)
    ax.text(0.068, 0.288, "钾肥：79% 的产量来自四个国家。", fontsize=7.8, color=SLATE,
            ha="left", va="center", zorder=7)
    ax.text(0.068, 0.252, "种子：约一半销售额集中在四家企业；农化：近三分之二销售额与四家企业有关。",
            fontsize=7.8, color=DARK, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图2_为什么增速在降")


def fig3():
    fig, ax = page(
        "局部中断，怎么会变成全局冲击",
        "一条化肥的传导链",
        source="来源：粮农组织报告列举的巴拿马运河与霍尔木兹海峡案例。",
        punch="供应链越高效，环节越少、库存越低，抗冲击能力反而越弱。",
        foot="说明：本图为传导机制的示意，不含具体价格变动数据。")

    flow(ax, [
        ("运输中断", "巴拿马运河干旱\n霍尔木兹海峡受阻", GRAY),
        ("能源化肥滞后", "运不出来\n价格上行", SLATE),
        ("农民成本上升", "投入品更贵\n种植意愿受影响", NAVY),
        ("粮价受冲击", "局部问题\n变成全球价格", RED),
    ], y=0.590, x0=0.045, w=0.209, h=0.140, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "还有一个被忽略的结构变化", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.412, "2007—2008 年，全球城市人口首次超过农村人口——生产者成了少数，消费者成了多数。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "低收入国家人口比例从 2000 年的 40% 以上降到 2024 年的 10% 以下。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "中间环节（贸易、加工、物流）的重要性被放大——越来越值钱，也越来越关键。",
            fontsize=7.6, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图3_脆弱性从哪来")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
