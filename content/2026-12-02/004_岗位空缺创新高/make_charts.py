# -*- coding: utf-8 -*-
"""
《岗位空缺创了新高，可没人招人》配套图表

事实口径（美国劳工部 JOLTS，经财联社 2026-12-02 报道）：
  · 截至 2026-10 最后一个工作日，职位空缺增加 21.4 万，达 773.9 万（2024-05 以来最高）。
  · 10 月招聘人数减少 10.4 万至 536.5 万，招聘率 3.4%。
  · 劳动力市场呈「低招聘、低裁员」特征。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "空缺在涨，招聘在降",
        "两个数字，方向相反",
        source="来源：美国劳工部 JOLTS 数据，经财联社 2026-12-02 报道。月度数据存在修正可能。",
        punch="企业不是在扩张，是在观望。",
        foot="事实来源：空缺 773.9 万（+21.4 万，2024-05 以来最高）；"
             "招聘 536.5 万（-10.4 万），招聘率 3.4%。")

    card(ax, 0.045, 0.470, 0.400, 0.200, NAVY, lw=1.3)
    ax.text(0.070, 0.628, "职位空缺", fontsize=8.4, color=NAVY, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.565, "773.9 万", fontsize=21.0, color=NAVY, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.505, "增 21.4 万，两年半新高", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.545, 0.470, 0.400, 0.200, RED, lw=1.3)
    ax.text(0.570, 0.628, "实际招聘", fontsize=8.4, color=RED, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.565, "536.5 万", fontsize=21.0, color=RED, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.505, "减 10.4 万，招聘率 3.4%", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.045, 0.300, 0.900, 0.135, LIGHT, face="white")
    ax.text(0.068, 0.400, "这叫「低招聘、低裁员」", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.358, "企业既不认为要大规模扩张，也不认为要大规模收缩，所以维持现状。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.322, "挂着岗位，但不急着填。",
            fontsize=8.0, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_两个数字")


def fig2():
    fig, ax = page(
        "对不同的人，意义完全不同",
        "在职的安全，找工作的难",
        source="来源：基于数据的分析。",
        punch="失业率低和找工作难，可以同时成立。",
        foot="说明：失业率统计的是「有没有工作」，不统计「找工作有多难」。")

    columns(ax, [
        ("已经上班的人", TEAL, "相对安全",
         "· 裁员少，失业风险低\n"
         "· 手里有工作的人更稳\n"
         "· 但涨薪空间也有限\n"
         "· 跳槽机会变少",
         "处境", "稳，但缺机会。"),
        ("正在找工作的人", RED, "机会变少",
         "· 招聘在减少，竞争更激烈\n"
         "· 应届生、转行者受影响最大\n"
         "· 没有经验的先被筛掉\n"
         "· 等待周期变长",
         "处境", "难，不是因为没岗位，\n是没人真的想招。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图2_低招聘低裁员")


def fig3():
    fig, ax = page(
        "为什么企业选择「等」",
        "三个背景，一个结果",
        source="来源：基于公开信息的分析。",
        punch="空缺多不等于订单多，有些岗位是为了「储备」挂的。",
        foot="说明：本图为原因的定性分析，缺乏可对应到招聘减少的量化证据。")

    flow(ax, [
        ("政策不确定", "关税、产业政策\n方向在变", SLATE),
        ("AI 替代效应", "部分岗位\n需求在减少", NAVY),
        ("需求不明", "有岗位上没活\n不敢扩张", RED),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "对中国就业的三点参照", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("招工难与就业难并存", "工厂招不到愿意上产线的年轻人，同时毕业生找不到对口工作。"),
        ("平台是蓄水池", "外卖、网约车、快递吸纳大量就业，但稳定性与保障是问题。"),
        ("匹配才是核心", "岗位数量不是核心问题，技能与需求的错配才是。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.4, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.265, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_为什么选择等")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
