# -*- coding: utf-8 -*-
"""
《机器人必须让人认得出它是机器人》配套图表

事实口径（科技部《智能机器人研发伦理指引》，2026-11-30 发布）：
  · 应设置易于识别的身份标识，显著表明智能机器人身份，不得隐瞒非人类属性
    或刻意模仿人类身份导致误认。
  · 坚持人类主导原则，确保处于人类有效监督、授权与可中止控制之下；
    建立人工干预与控制权切换机制，支持必要时暂停、调整或终止。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "两句话，两个底线",
        "让人认得出，让人能叫停",
        source="来源：科技部《智能机器人研发伦理指引》2026-11-30 发布，经科创板日报报道。",
        punch="技术可以越来越像人，但「像」不等于「是」。",
        foot="事实来源：应设置易于识别的身份标识；坚持人类主导，确保有效监督、授权与可中止控制。")

    card(ax, 0.045, 0.470, 0.400, 0.228, NAVY, lw=1.3)
    ax.text(0.070, 0.652, "第一句：让人认得出", fontsize=8.4, color=NAVY,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.070, 0.596, "身份标识 + 显著表明", fontsize=9.4, color=DARK,
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.550, "不得隐瞒非人类属性\n不得刻意模仿导致误认", fontsize=7.2,
            color=GRAY, ha="left", va="top", zorder=7, linespacing=1.9)

    card(ax, 0.545, 0.470, 0.400, 0.228, RED, lw=1.3)
    ax.text(0.570, 0.652, "第二句：让人能叫停", fontsize=8.4, color=RED,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.570, 0.596, "监督 + 授权 + 可中止", fontsize=9.4, color=DARK,
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.550, "建立干预与控制权切换机制\n支持暂停、调整或终止", fontsize=7.2,
            color=GRAY, ha="left", va="top", zorder=7, linespacing=1.9)

    card(ax, 0.045, 0.300, 0.900, 0.135, LIGHT, face="white")
    ax.text(0.068, 0.400, "为什么是这两条", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.358, "对方是不是人，直接影响你的判断和决定；能不能叫停，决定谁在控制。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.322, "本质是把「知情权」和「控制权」还给人类。",
            fontsize=7.8, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_两条核心原则")


def fig2():
    fig, ax = page(
        "会先在这些地方遇到",
        "「是不是人」正在变成需要确认的问题",
        source="来源：基于公开信息的场景举例，不代表这些场景已普遍部署。",
        punch="看到「我是智能机器人」的提示，那不是客套，是合规要求。",
        foot="说明：本图为场景举例，不含部署规模数据。")

    flow(ax, [
        ("电话客服", "声音像真人\n但可能不是", SLATE),
        ("在线咨询", "回答问题很快\n不会累", SLATE),
        ("展厅与商场", "外形接近人\n接待与引导", NAVY),
        ("直播与短视频", "虚拟主播\n带货与讲解", RED),
    ], y=0.590, x0=0.045, w=0.200, h=0.140, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "哪一类场景最需要标识", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("涉及利益", "推荐商品、销售服务——对方的身份会影响你的决定。"),
        ("涉及情感", "陪伴、陪护——误认会带来情感上的伤害。"),
        ("涉及责任", "出了问题，找谁说？得知道对方是谁。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_会在哪些场景遇到")


def fig3():
    fig, ax = page(
        "指引不是红线",
        "它给方向，不给罚则",
        source="来源：基于政策文件性质的说明。",
        punch="在技术早期把原则说清楚，后面立规就有依据。",
        foot="说明：伦理指引不具强制约束力，与强制性标准、法规在效力上不同。")

    columns(ax, [
        ("强制性标准", SLATE, "不满足不能卖",
         "· 有明确的技术指标\n"
         "· 有检测与认证流程\n"
         "· 不达标不能生产、不能销售\n"
         "· 有对应罚则",
         "效力", "硬约束。"),
        ("伦理指引", NAVY, "方向性要求",
         "· 原则性表述，无具体指标\n"
         "· 无检测认证流程\n"
         "· 无直接罚则\n"
         "· 为后续立法提供依据",
         "效力", "软约束。\n价值在「提前定调」。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图3_指引与强制的区别")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
