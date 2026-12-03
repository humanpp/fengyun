# -*- coding: utf-8 -*-
"""《时速 120 公里的 L3 测试牌照，意味着什么》配套图表

事实口径：
  · 比亚迪获时速 120 公里 L3 自动驾驶测试牌照，多辆 L3 车型投入实测
    （陆家嘴财经早餐 2026-12-03 引述）。
  · 国内首部 L3、L4 强制国标 2027-07-01 实施（中国汽车工业信息网 2026-11-27）。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "三个概念，别混在一起",
        "标准、牌照、准入，是三件事",
        source="来源：基于公开政策与报道的区分。测试牌照不等同销售许可。",
        punch="它拿到的是「上路做实验」的资格，不是「可以卖 L3 车」的资格。",
        foot="说明：L3 测试的具体路段与条件以主管部门批复为准。")

    rows = [
        ("标准", "规定什么条件算 L3、怎么测、出事谁负责（2027-07-01 实施）", NAVY),
        ("测试牌照", "允许在指定路段、指定条件下上路测试——比亚迪拿到的是这个", RED),
        ("量产准入", "通过认证、可以上市销售——消费者能买到的 L3", SLATE),
    ]
    y = 0.680
    for name, note, color in rows:
        card(ax, 0.045, y - 0.110, 0.900, 0.122, color, lw=1.2)
        ax.text(0.070, y - 0.045, name, fontsize=8.6, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.200, y - 0.045, note, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.126

    card(ax, 0.045, 0.200, 0.900, 0.080, LIGHT, face=PALE)
    ax.text(0.068, 0.258, "120 公里时速，意味着测试场景从城市道路扩展到了高速公路。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.222, "车速 120 公里时每秒前进 33 米——感知、决策、执行都必须在极短时间内完成。",
            fontsize=7.8, color=DARK, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_这张牌照")


def fig2():
    fig, ax = page(
        "从测试到量产，五步",
        "每一步都不短",
        source="来源：基于公开政策与产业流程的梳理。",
        punch="「拿到测试牌照」到「你能买到」，中间还有相当长的距离。",
        foot="说明：本图为流程梳理，各阶段时长因企业与技术方案而异。")

    flow(ax, [
        ("测试", "指定路段跑\n积累里程", GRAY),
        ("标准落地", "2027-07\n国标实施", SLATE),
        ("认证准入", "通过测试认证\n证明安全性", NAVY),
        ("责任保险", "谁担责\n怎么赔", TEAL),
    ], y=0.590, x0=0.045, w=0.209, h=0.140, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "最容易被低估的一步", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.412, "用户教育。用户必须清楚知道：什么条件下能用、什么时候必须接管。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.370, "误用是 L3 最大的风险——不是技术不成熟，是人以为自己可以脱手。",
            fontsize=7.8, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图2_从测试到量产")


def fig3():
    fig, ax = page(
        "对买车的人，四条",
        "能力与责任，要分开看",
        source="来源：基于公开信息的建议性说明。",
        punch="一个系统能做什么，和它出事谁负责，是两件事。",
        foot="说明：本文不构成购车建议。")

    rows = [
        ("短期买不到", "现在宣传的「高阶智驾」绝大多数仍是 L2：系统辅助，人负责。", SLATE),
        ("路线已清楚", "高速优先、责任向车企转移、冗余设计成标配。", NAVY),
        ("看对应关系", "能力与责任要匹配，只有后者明确，前者才有意义。", RED),
        ("别被话术带偏", "「L2.9」「准 L3」这类表述，标准实施后会收敛。", TEAL),
    ]
    y = 0.700
    for name, note, color in rows:
        card(ax, 0.045, y - 0.084, 0.900, 0.094, color, lw=1.1)
        ax.text(0.070, y - 0.040, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.230, y - 0.040, note, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.116

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "这张牌照的意义不是「L3 来了」，是「L3 开始从标准走向实践」。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_对买车的人")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
