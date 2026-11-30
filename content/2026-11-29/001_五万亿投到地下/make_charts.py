# -*- coding: utf-8 -*-
"""
《5 万亿要投到地下去：77 万公里管网，正在换一遍》配套图表

事实口径（新华财经 2026-11-29，经新浪财经转载）：
  · 2026 年 4 月政治局会议将城市地下管网纳入"六张网"。
  · 国家发改委测算："十五五"投资约 5 万亿元，建设改造管网约 77 万公里。
  · 王复明院士团队"城市地下排水管道灾变防控与非开挖修复成套技术及装备"
    获 2025 年度国家科技进步奖二等奖。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, flow, columns)


def fig1():
    fig, ax = page(
        "三个数字，一条看不见的基建",
        "「十五五」期间城市地下管网的规模",
        source="来源：国家发展改革委测算，经新华财经 2026-11-29 报道。"
               "为规划期投资规模估计，实际可能调整。",
        punch="77 万公里，接近绕地球赤道 19 圈。",
        foot="事实来源：投资约 5 万亿元、建设改造管网约 77 万公里（国家发改委测算）；"
             "2026 年 4 月政治局会议纳入「六张网」。")

    kpi_row(ax, [
        ("「十五五」投资", "5 万亿", "城市地下管网", NAVY),
        ("建设改造管网", "77 万公里", "燃气、供排水、供热", TEAL),
        ("统筹框架", "六张网", "2026 年 4 月政治局会议", SLATE),
    ], x0=0.045, y=0.560, w_each=0.283, h=0.140, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.180, LIGHT, face="white")
    ax.text(0.068, 0.455, "先说清楚：这不是新建，主要是改造", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.435, 0.435], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("先天", "几十年前铺的管网，材料、标准、寿命都已到期。"),
        ("后天", "埋在地下看不见，坏了才修，小病拖成大病。"),
        ("结果", "爆管、路面塌陷、内涝、河流污染，反复发生。"),
    ]
    y = 0.398
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.5, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_三个数字")


def fig2():
    fig, ax = page(
        "从「坏了才修」到「可测可诊可预警」",
        "治理逻辑的变化，比投资规模更值得看",
        source="来源：对 2026-11-29 新华财经报道的归纳。",
        punch="在城市里，非开挖的总成本往往更低。",
        foot="说明：本图为治理逻辑的对比，不含具体项目的成本数据。")

    columns(ax, [
        ("过去的做法", GRAY, "开挖更换",
         "· 切开路面，挖出旧管，换新管\n"
         "· 材料便宜，但封路与恢复路面成本高\n"
         "· 工期长，扰民，扬尘\n"
         "· 坏了才修，没有预警",
         "结果", "修一次扰一次，\n路面反复开挖本身也是成本。"),
        ("现在的方向", NAVY, "非开挖修复",
         "· 从检查井进入，在旧管内「长」出新管\n"
         "· 检测机器人先查、模型判读、按风险排序\n"
         "· 不破路，工期短，社会成本低\n"
         "· 数据沉淀为管网「健康档案」",
         "结果", "技术贵，但不动路面；\n规模上来后单价在下降。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图2_从补短板到提韧性")


def fig3():
    fig, ax = page(
        "钱会花在四个环节",
        "从一次性工程，变成长期服务",
        source="来源：基于公开信息与 2026-11-29 报道的结构性梳理，不指向具体企业。",
        punch="要修先要查——检测是最先受益的环节。",
        foot="说明：本图为产业链环节的归纳，不构成投资判断或采购建议。")

    flow(ax, [
        ("检测装备", "机器人、雷达、声呐\n要修先要查", NAVY),
        ("修复材料", "内衬管、喷涂、树脂\n工艺要求高", TEAL),
        ("施工服务", "技术活，专业队伍\n地方性企业多", SLATE),
        ("数字平台", "GIS、监测预警\n决定能否持续运营", RED),
    ], y=0.590, x0=0.045, w=0.200, h=0.135, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "一个容易被忽略的转向", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.412, "住建部提的是「城市基础设施生命线安全工程」，不是单纯的工程建设。",
            fontsize=8.0, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "这意味着钱不只花在「建」上，也花在「长期看着」上。",
            fontsize=8.0, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.328, "对产业来说，这是从「一次性工程」变成「长期服务」的机会。",
            fontsize=8.0, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图3_钱花在四个环节")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
