# -*- coding: utf-8 -*-
"""《车价没降，但你觉得优惠更大了》配套图表

事实口径（腾讯新闻 2026-12-04；汽车之家经销商行情 2026-12-03）：
  · 10 月经销商库存预警指数 62.2%（荣枯线 50%）。
  · 综合优惠常由现金/置换/金融/权益四部分构成。
  · 卡罗拉直降 3.8 万、凯美瑞 3.7 万、库斯途 4.6 万（特定年款）。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "五万优惠，只有两万是你的",
        "「综合优惠」的典型拆法",
        source="来源：腾讯新闻 2026-12-04；终端报价整理。",
        punch="四项里，只有第一项人人可拿。",
        foot="说明：拆法为终端常见结构举例，不代表具体品牌。")

    kpi_row(ax, [
        ("经销商库存预警", "62.2", "荣枯线 50% 之上", RED),
        ("销售口中的总优惠", "5万", "「综合优惠」口径", NAVY),
        ("人人可拿的现金", "2万", "无条件的那部分", TEAL),
    ], x0=0.045, y=0.590, w_each=0.270, h=0.150, gap=0.030)

    card(ax, 0.045, 0.320, 0.900, 0.195, LIGHT, face="white")
    ax.text(0.068, 0.482, "另外三万，都带条件", fontsize=8.6,
            color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.464, 0.464], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.424, "置换补贴 1 万（要有旧车）、金融贴息 1 万（要贷款）、选装权益 1 万（要选装）。",
            fontsize=7.9, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "没有旧车、不贷款、不选装的人，真实让利就是 2 万。",
            fontsize=7.9, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_三个数")


def fig2():
    fig, ax = page(
        "三种工具，各筛一种人",
        "置换筛人、金融筛时间、权益最轻",
        source="来源：腾讯新闻 2026-12-04；一汽-大众等终端政策。",
        punch="优惠从「价格科目」挪到了「费用科目」。",
        foot="说明：三种工具为终端常见做法归纳。")

    columns(ax, [
        ("置换补贴", NAVY, "筛人",
         "· 手里有旧车才能拿\n"
         "· 一汽-大众 1.4 万元换购\n"
         "· 顺手把旧车源收进体系\n"
         "· 付现金，换销量和车源",
         "妙处", "转化成本最低\n那批人被圈出来"),
        ("金融贴息", RED, "筛时间",
         "· 一次性让利感知强\n"
         "· 拆成三年免息感知变钝\n"
         "· 厂家支出的是资金成本\n"
         "· 账面上比给现金便宜",
         "妙处", "同样的钱\n买到更长的感知"),
        ("权益包", TEAL, "最轻",
         "· 终身质保、充电权益\n"
         "· 辅助驾驶使用权\n"
         "· 兑现条件各不相同\n"
         "· 最容易被过度使用",
         "妙处", "不动指导价\n不进降价统计"),
    ], y=0.355, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_优惠换了名字")


def fig3():
    fig, ax = page(
        "为什么是今年",
        "三个压力，一个出口",
        source="来源：腾讯新闻 2026-12-04；汽车之家行情 2026-12-03。",
        punch="降价伤品牌，给权益不伤指导价。",
        foot="说明：三条为定性分析，非企业官方表述。")

    flow(ax, [
        ("利润太薄", "价格战三年\n再降就是亏", SLATE),
        ("政策窗口", "以旧换新\n本就是置换逻辑", NAVY),
        ("年度考核", "12 月冲量\n必须交卷", RED),
        ("优惠换名字", "从降价\n到给权益", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "清库存还在，但只在特定车上", fontsize=8.6,
            color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("卡罗拉", "2026 款 1.2T 精英版：裸车 8.68 万，指导价 12.48 万，直降 3.8 万。"),
        ("凯美瑞", "2027 款部分车型：优惠 3.7 万元。"),
        ("库斯途", "部分车型：优惠 4.6 万元，多附店内保险、店内置换条件。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.136, y, text, fontsize=6.6, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_三个工具")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
