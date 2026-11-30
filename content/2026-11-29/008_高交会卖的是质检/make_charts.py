# -*- coding: utf-8 -*-
"""
《高交会成交 1750 亿：AI 卖得最好的，不是聊天机器人》配套图表

事实口径（中国新闻网 2026-11-28，经环球网转载）：
  · 第二十八届高交会 2026-11-28 深圳闭幕，意向成交额突破 1750 亿元。
  · 思谋科技视觉传感器：毫秒级、微米级；最快一秒 50 个元器件；
    截至 2025 年底全球交付约 14 万个工业 AI 智能体，累计检测超 170 亿件。
  · 吉翼"小睦"药店场景：不改货架布局即可接入，延伸至 24 小时。
  · 反重力"飞行摩托"：168 个螺旋桨，个别故障仍可稳定飞行。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "卖出去的是三个具体的东西",
        "不是通用智能，是解决一个具体问题",
        source="来源：中国新闻网 2026-11-28 报道（第二十八届高交会）。",
        punch="买能力需要想象力，买东西只需要预算。",
        foot="事实来源：视觉传感器（一秒 50 个元器件）、药店机器人「小睦」、"
             "168 螺旋桨飞行摩托，据高交会现场报道。")

    columns(ax, [
        ("工业质检", NAVY, "看得比人快",
         "· 毫秒级速度、微米级精度\n"
         "· 一秒可检测 50 个元器件\n"
         "· 找划痕、灰尘、焊错\n"
         "· 替代「用眼睛看」这道工序",
         "卖点", "漏检率下降，\n人工从判断转为复判。"),
        ("药店机器人", TEAL, "把营业时间拉长",
         "· 语音接待、选购引导、取货配送\n"
         "· 不改货架和布局即可接入\n"
         "· 夜间可独立承担基础购药\n"
         "· 白天协助店员接待与取货",
         "卖点", "不改造门店，\n这是能落地的关键。"),
        ("低空装备", RED, "安全冗余",
         "· 168 个螺旋桨\n"
         "· 个别螺旋桨故障仍可稳定飞行\n"
         "· 桨叶小且被包覆，触碰不易受伤\n"
         "· 从「飞起来」转向「飞得安全」",
         "卖点", "把「敢用」放在\n「炫技」之前。"),
    ], y=0.330, h=0.400, x0=0.045, gap=0.018, w=0.290)

    save(fig, "图1_三个落地场景")


def fig2():
    fig, ax = page(
        "14 万个智能体，170 亿件检测",
        "AI 在制造业已经不是试点，是规模化部署",
        source="来源：企业披露口径（2026-11-28 高交会），未获第三方核实。",
        punch="不惊艳，但很实用；不通用，但能算账。",
        foot="说明：数量为企业自述，部署数与活跃数不同，实际运行情况未披露。")

    kpi_row(ax, [
        ("工业 AI 智能体", "14 万个", "截至 2025 年底全球交付", NAVY),
        ("累计检测量", "170 亿件", "产品与组件", TEAL),
        ("单台检测速度", "50 个/秒", "电子元器件", RED),
    ], x0=0.045, y=0.570, w_each=0.283, h=0.145, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.190, LIGHT, face="white")
    ax.text(0.068, 0.462, "它部署在哪", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.442, 0.442], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("执行层", "不做「生产什么」的决定，做「这个零件有没有瑕疵」的判断。"),
        ("单道工序", "不替代整个岗位，替代岗位里「用眼睛看」这个动作。"),
        ("专用能力", "会看元器件划痕的模型，不会看布料瑕疵，每个场景单独训练。"),
    ]
    y = 0.405
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图2_十四万个智能体")


def fig3():
    fig, ax = page(
        "为什么这些能卖，聊天机器人卖不动",
        "四个条件，缺一个都难成交",
        source="来源：基于高交会公开报道的归纳。",
        punch="消费级 AI 靠体验，企业级 AI 靠 ROI 和交付。",
        foot="说明：本图为落地条件的归纳，不含具体成交数据。")

    flow(ax, [
        ("痛点明确", "一句话说清\n不用解释", NAVY),
        ("账能算", "省多少人工\n客户自己算得出", TEAL),
        ("不改流程", "接进去就能用\n不让客户大动干戈", SLATE),
        ("有形交付", "买的是东西\n不是一个能力", RED),
    ], y=0.590, x0=0.045, w=0.200, h=0.140, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "对话式 AI 的三道坎", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("需求不刚性", "企业可以不用聊天机器人，但必须有质检。"),
        ("价值难量化", "客服机器人省了多少成本，很难算清。"),
        ("责任模糊", "AI 说错话造成损失，谁负责？质检判定错了好追溯。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.4, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_为什么能卖")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
