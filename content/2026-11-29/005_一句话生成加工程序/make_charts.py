# -*- coding: utf-8 -*-
"""
《对着机床说一句话，五分钟出加工程序》配套图表

事实口径（行业资讯《2026.11.29 产业趋势札记》引述，二手转述）：
  · 山东滕州"中国中小机床之都"；清峦福兴工人对机床说话，
    五分钟生成复杂加工程序，此前手写需两天；已出货八千余台智能机床。
  · 钢厂 AI 称重切割：老师傅两千条经验入模型，切割误差 0.2% 以内。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "两天，和五分钟",
        "同一个零件的加工程序，写法的差别",
        source="来源：行业资讯引述企业说法（2026-11-29），属二手转述，以企业披露为准。",
        punch="差的不是效率，是门槛。",
        foot="说明：数据为转述口径，未经第三方核实；实际编程时间因零件复杂度差异很大。")

    card(ax, 0.045, 0.470, 0.400, 0.200, GRAY, lw=1.3)
    ax.text(0.070, 0.628, "过去：人工手写", fontsize=8.4, color=SLATE,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.070, 0.565, "2 天", fontsize=30.0, color=SLATE,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.070, 0.505, "看图纸、定工艺、算参数、排刀路", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.545, 0.470, 0.400, 0.200, NAVY, lw=1.3)
    ax.text(0.570, 0.628, "现在：说一句话", fontsize=8.4, color=NAVY,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.570, 0.565, "5 分钟", fontsize=30.0, color=NAVY,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.570, 0.505, "模型生成程序，人工审核后上机", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.045, 0.300, 0.900, 0.135, LIGHT, face="white")
    ax.text(0.068, 0.400, "为什么这件事重要", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.358, "写程序难的不是知识，是经验：材料批次、机床刚性、刀具磨损，",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.322, "这些「做过很多次才知道」的东西，过去只长在老师傅身上。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图1_两天与五分钟")


def fig2():
    fig, ax = page(
        "经验怎么变成模型",
        "四步：记录、训练、调用、反馈",
        source="来源：基于公开案例的路径归纳，非官方技术方案。",
        punch="一个老师傅的经验，过去只能带几个徒弟；现在能被所有工位调用。",
        foot="说明：本图为技术路径的归纳，不代表任何具体企业的实现方式。")

    flow(ax, [
        ("记录", "把老师傅的判断\n变成结构化数据", GRAY),
        ("训练", "让模型学会\n参数怎么配", NAVY),
        ("调用", "自然语言下指令\n输出可执行程序", TEAL),
        ("反馈", "实际结果回流\n持续优化", RED),
    ], y=0.590, x0=0.045, w=0.200, h=0.140, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "同一个逻辑，在别的车间也成立", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.412, "钢厂把老师傅两千条经验喂给模型，钢坯称重切割误差控制在 0.2% 以内。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "本质相同：把「不可复制的手艺」，变成「可复制的系统能力」。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_经验怎么变成模型")


def fig3():
    fig, ax = page(
        "门槛消失之后",
        "利好、转移、和新的压力同时出现",
        source="来源：基于公开信息的产业推演。",
        punch="门槛消失的另一面，是差异化空间被压缩。",
        foot="说明：本图为影响面的定性推演，不含具体的市场数据。")

    columns(ax, [
        ("中小厂", NAVY, "能力上限被抬高",
         "· 接不了的高精度订单，现在可能接得了\n"
         "· 不再依赖「有没有老师傅」\n"
         "· 而依赖「有没有好模型」\n"
         "· 小批量多品种变得可行",
         "代价", "大家都做得出合格品时，\n价格战就会来。"),
        ("老师傅", TEAL, "价值转移，不是消失",
         "· 从「亲手写程序」\n　变成「训练模型、审核输出」\n"
         "· 会调模型的老技师更值钱\n"
         "· 处理异常的能力更稀缺",
         "代价", "只靠手写速度的人，\n溢价会下降。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图3_门槛消失之后")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
