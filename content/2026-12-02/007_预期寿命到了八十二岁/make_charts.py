# -*- coding: utf-8 -*-
"""《中国人的预期寿命到了 82.18 岁》配套图表

事实口径（国家统计局纲要中期统计监测报告，2026-12）：
  · 2025 年新生儿死亡率 2.3‰、婴儿 3.8‰、5 岁以下 5.4‰，均较 2020 年下降。
  · 妇女人均预期寿命 82.18 岁，比 2020 年提高 1.30 岁。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "五年，提高 1.3 岁",
        "2025 年的几组健康数据",
        source="来源：国家统计局纲要中期统计监测报告，2026-12 发布。预期寿命为推算指标。",
        punch="这不是某一项技术突破，是一张覆盖到县乡的网。",
        foot="事实来源：新生儿 2.3‰、婴儿 3.8‰、5 岁以下 5.4‰；妇女人均预期寿命 82.18 岁。")

    kpi_row(ax, [
        ("人均预期寿命", "82.18 岁", "妇女，比 2020 年 +1.30", NAVY),
        ("婴儿死亡率", "3.8‰", "每千名活产", TEAL),
        ("5 岁以下", "5.4‰", "较 2020 年下降", SLATE),
    ], x0=0.045, y=0.575, w_each=0.283, h=0.145, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.190, LIGHT, face="white")
    ax.text(0.068, 0.462, "「预期寿命」不是「平均死亡年龄」", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.442, 0.442], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.402, "它是基于当年各年龄段死亡率的推算：假设死亡率不变，当年出生的人平均能活多久。",
            fontsize=7.7, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.362, "所以它反映的是「当下的健康条件」，不是「某个人能活多久」。",
            fontsize=7.7, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_几个数字")


def fig2():
    fig, ax = page(
        "改善靠的是什么",
        "三件事叠加，而不是单点突破",
        source="来源：基于公开信息的分析。",
        punch="住院分娩、产前筛查、基层妇幼网络——一张网的作用。",
        foot="说明：本图为因素归纳，不含具体的覆盖率数据。")

    flow(ax, [
        ("产科与新生儿科", "住院分娩率提高\n高危转诊能力增强", NAVY),
        ("产前筛查", "出生缺陷早发现\n降低新生儿风险", TEAL),
        ("基层妇幼网络", "孕期建档到产后访视\n农村作用尤其明显", SLATE),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "但数据有「看不见的部分」", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.412, "一是预期寿命为「预期」，假设死亡率不变，实际会变。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.374, "二是平均值掩盖差异，城乡、地区、群体之间仍有明显差距。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.332, "三是寿命延长不等于健康寿命延长——带病生存的时间也可能变长。",
            fontsize=7.6, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图2_靠什么改善")


def fig3():
    fig, ax = page(
        "对普通人的三层意义",
        "养老、慢病、医疗资源",
        source="来源：基于公开信息的推演。",
        punch="60 岁退休后的生活，可能有 25 年甚至更久。",
        foot="说明：本图为影响的定性分析，不构成养老或保险建议。")

    columns(ax, [
        ("养老规划", NAVY, "按更长的年限算",
         "· 退休后的生活年限可能延长\n"
         "· 储蓄与养老金需覆盖更长时间\n"
         "· 越早规划，压力越小",
         "提醒", "长寿是好事，\n但要有准备。"),
        ("健康管理", TEAL, "慢病更重要",
         "· 带病生存时间可能延长\n"
         "· 血压、血糖、体重的价值上升\n"
         "· 早筛早治的收益更高",
         "提醒", "活得久，\n也要活得好。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图3_数据背后的差距")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
