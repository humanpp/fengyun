# -*- coding: utf-8 -*-
"""
《24 个省改了电价规则：保底的电量，少了两成多》配套图表

事实口径（第一财经 2026-11-29 梳理）：
  · 24 省下发 2027 年度机制电价竞价细则，11 省公示结果。
  · 辽宁、广西、四川、湖南、北京机制电量降幅均超 25%。
  · 黑龙江、吉林、新疆单体项目可申报上限下调至 50%—60%。
  · 新疆光伏机制电价 0.15 → 0.259 元/千瓦时；甘肃、黑龙江风电涨幅超 24%。
  · 制度框架来自 136 号文。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "量在缩，价在升",
        "机制电量减少，部分洼地电价修复",
        source="来源：第一财经 2026-11-29 梳理，为媒体统计口径，各省正式文件为准。",
        punch="机制只托底一部分电量，剩下的大部分要自己去市场里挣。",
        foot="事实来源：辽宁、广西、四川、湖南、北京机制电量降幅超 25%；"
             "新疆光伏机制电价 0.15 → 0.259 元/千瓦时。")

    card(ax, 0.045, 0.470, 0.400, 0.200, RED, lw=1.3)
    ax.text(0.070, 0.628, "机制电量", fontsize=8.4, color=RED, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.565, "降 25% 以上", fontsize=17.0, color=RED, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.505, "辽宁、广西、四川、湖南、北京", fontsize=7.2, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.545, 0.470, 0.400, 0.200, TEAL, lw=1.3)
    ax.text(0.570, 0.628, "机制电价", fontsize=8.4, color=TEAL, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.565, "涨 24% 以上", fontsize=17.0, color=TEAL, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.505, "甘肃、黑龙江风电；新疆光伏", fontsize=7.2, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.045, 0.300, 0.900, 0.135, LIGHT, face="white")
    ax.text(0.068, 0.400, "为什么两头同时动", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.358, "总量上，机制覆盖的电量在减少；单价上，过去定得太低的地方在往上修。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.322, "不是矛盾，是两个调整同时发生。",
            fontsize=7.8, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_量缩价升")


def fig2():
    fig, ax = page(
        "收益结构变了",
        "从「靠机制托底」，到「机制保一部分＋市场挣一部分」",
        source="来源：基于 136 号文框架与各省细则的机制说明。",
        punch="收益的确定性下降，但天花板没被完全封死。",
        foot="说明：本图为结算机制的结构说明，不涉及具体电站的收益测算。")

    columns(ax, [
        ("过去", GRAY, "固定电价",
         "· 新增项目电价相对固定\n"
         "· 收益可预期，融资容易\n"
         "· 缺乏降本与调节的动力\n"
         "· 全部电量都有托底",
         "问题", "保得太久，行业\n缺少真实价格信号。"),
        ("现在", NAVY, "机制＋市场",
         "· 机制电量逐年竞价形成\n"
         "· 各地确定机制电量规模\n"
         "· 超出部分进入市场交易\n"
         "· 价格洼地逐步修复",
         "问题", "收益确定性下降，\n更考验运营能力。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图2_为什么量缩价升")


def fig3():
    fig, ax = page(
        "三种区域，三种处境",
        "收益越来越取决于「电发在哪里」",
        source="来源：第一财经 2026-11-29 梳理。",
        punch="过去算资源好不好，现在还要算能不能就地消纳。",
        foot="说明：本图为区域特征的归纳，不构成任何地区的投资建议。")

    rows = [
        ("西北、东北", "价升量缩", "资源好、装机多，本地消纳有限，电价过去定得低。", RED),
        ("西南", "高位平稳", "水电富集，新能源占比相对低，电价水平本就较高。", TEAL),
        ("华南负荷大省", "价承压、量扩容", "需求大、消纳好，但竞争激烈，电价上不去。", SLATE),
    ]
    y = 0.650
    for name, tag, note, color in rows:
        card(ax, 0.045, y - 0.100, 0.900, 0.115, color, lw=1.2)
        ax.text(0.070, y - 0.042, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.230, y - 0.042, tag, fontsize=8.0, color=DARK,
                ha="left", va="center", zorder=7)
        ax.text(0.420, y - 0.042, note, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.130

    card(ax, 0.045, 0.185, 0.900, 0.080, LIGHT, face=PALE)
    ax.text(0.068, 0.225, "电价波动变大之后，「什么时候发电、什么时候存电」就变得重要——这是储能被押注的原因之一。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_三类主体的处境")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
