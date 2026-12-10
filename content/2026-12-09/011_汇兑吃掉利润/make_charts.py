# -*- coding: utf-8 -*-
"""《挖机多卖了两成，利润却第一次变成负增长》配套图表

事实口径：
  · 1—10 月挖机 +22.0%、装载机 +23.5%、叉车 +16.9%；出口额 595.63 亿美元 +22.7%。
  · 头部海外收入占比：三一 59.88%、中联 57.25%、柳工 50.57%、徐工 50.48%。
  · 前三季利润为 2022 年以来同期首次负增长；上半年汇兑损失超前四年任一全年。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "海外收入过半了",
        "四家头部企业上半年海外营收占比（%）",
        source="来源：公司半年报，经同花顺 2026-12-04 引述。",
        punch="海外从「补充」变成了「核心利润来源」。",
        foot="说明：为公司披露口径，不同企业统计范围略有差异。")

    hbars(ax, [
        ("三一重工", 59.88, RED),
        ("中联重科", 57.25, NAVY),
        ("柳工", 50.57, TEAL),
        ("徐工机械", 50.48, SLATE),
    ], x_right=0.780, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{:.2f}%", label_size=8.8, value_size=10.0, scale=59.88)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "出口结构也在变", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("不再只靠挖机", "铲土运输机械出口增长 38.1%，是七类里最高。"),
        ("区域在切换", "拉美挖机 +66.8%，越南 +122.4%，哥伦比亚 +299.6%。"),
        ("但汇率风险", "收入是外币，成本是人民币，中间隔着汇率。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.186, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_海外占比")


def fig2():
    fig, ax = page(
        "卖得更多，赚得更少",
        "2026 年前三季度的四个关键数",
        source="来源：财信证券 2026-12-09；中国工程机械工业协会。",
        punch="毛利率没变、净利率下滑——问题出在毛利率以下。",
        foot="说明：汇兑损益含已实现与未实现两部分，后者不影响当期现金流。")

    kpi_row(ax, [
        ("出口额", "595.63 亿", "美元，+22.7%", RED),
        ("挖机出口", "105.4 亿", "美元，+23.6%", NAVY),
        ("上半年汇兑损失", "超四年任一全年", "损益绝对值", TEAL),
        ("前三季利润", "首次负增长", "2022 年以来同期", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "汇兑损失从哪来", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("已实现部分", "收款时的汇率比签约时低，换回的人民币变少。"),
        ("未实现部分", "报表日折算美元资产，人民币升值则账面缩水。"),
        ("差别在哪", "前者影响现金，后者只影响利润表。"),
        ("所以", "「利润负增长」和「现金流还行」可以同时成立。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图2_出口数据")


def fig3():
    fig, ax = page(
        "三条路，都不快",
        "出口企业应对汇率的方式",
        source="来源：行业公开资料汇总，2026-12。",
        punch="能做的只是把风险摊薄，不能消除。",
        foot="说明：为一般性应对方式归纳，不针对特定企业。")

    columns(ax, [
        ("方式一", NAVY, "金融套保",
         "· 远期结汇、外汇期权\n"
         "· 锁定未来汇率\n"
         "· 确定性最高\n"
         "· 要付「保险费」\n"
         "· 只能锁已签订单",
         "代价", "远期价差\n是成本\n不是免费"),
        ("方式二", RED, "本币结算",
         "· 跟客户谈用人民币\n"
         "· 彻底消除汇率风险\n"
         "· 新兴市场推进较快\n"
         "· 欧美市场难推\n"
         "· 客户手里没人民币",
         "代价", "谈判筹码\n不在自己\n手里"),
        ("方式三", TEAL, "海外产能",
         "· 本地生产本地结算\n"
         "· 同时规避关税\n"
         "· 头部密集建厂\n"
         "· 投资大周期长\n"
         "· 三到五年才盈利",
         "代价", "见效最慢\n但最彻底\n也最贵"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三个对策")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
