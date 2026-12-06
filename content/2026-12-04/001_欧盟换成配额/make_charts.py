# -*- coding: utf-8 -*-
"""《208 万辆出口之后，欧盟把关税换成了配额》配套图表

事实口径（乘联分会，经中国证券报/证券时报 2026-12-04 报道；欧盟 (EU)2026/2614 号条例）：
  · 2026 年 1—10 月对欧盟出口 208 万辆，超 2025 全年。
  · 混动配额 191,780 辆 / 200 天，分三期 86,301、88,219、17,260。
  · 中国品牌欧洲份额 12.7%；10 月对欧 25.2 万辆，环比 -10%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "208 万辆，和一道 19 万辆的闸门",
        "一边是创纪录的出口，一边是突然收紧的数量上限",
        source="来源：乘联分会，经中国证券报 2026-12-04 报道；欧盟 (EU)2026/2614 号条例。",
        punch="出口创新高与配额生效，是同一个月发生的事。",
        foot="说明：208 万辆为 1—10 月全部车型累计；19.18 万辆为 200 天混动配额，口径不同。")

    kpi_row(ax, [
        ("前 10 月对欧盟出口", "208万", "辆，超 2025 全年", NAVY),
        ("混动配额（200 天）", "19.2万", "辆，中国原产", RED),
        ("中国品牌欧洲份额", "12.7%", "主流价格带站住", TEAL),
    ], x0=0.045, y=0.590, w_each=0.270, h=0.150, gap=0.030)

    card(ax, 0.045, 0.320, 0.900, 0.195, LIGHT, face="white")
    ax.text(0.068, 0.482, "配额不是平均分的：前松后紧", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.464, 0.464], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.424, "第一期 86,301 辆　　第二期 88,219 辆　　第三期 17,260 辆",
            fontsize=8.4, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "最后一期只剩 1.7 万辆——年底冲量的空间被压掉了。",
            fontsize=7.8, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_闸门")


def fig2():
    fig, ax = page(
        "一个卡住的时间差",
        "配额在收紧的时候，自己的工厂还没跑顺",
        source="来源：欧盟 (EU)2026/2614 号条例；各车企公开的海外工厂进度报道 2026-12。",
        punch="一条总装线从下线到跑满，通常要一到两年。",
        foot="说明：爬坡周期为行业一般规律，非针对特定企业的预测。")

    flow(ax, [
        ("配额生效", "2026 年 12 月 1 日\n200 天临时措施", RED),
        ("工厂下线", "匈牙利、西班牙\n2026 年四季度起", SLATE),
        ("产能爬坡", "供应链本地配套\n质量稳定 1—2 年", NAVY),
        ("真正放量", "2027—2028 年\n才谈得上覆盖配额", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.320, 0.900, 0.215, LIGHT, face="white")
    ax.text(0.068, 0.502, "填这个时间差，只有三条路", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("换单价", "把高毛利车型优先塞进配额，用单价换总量。"),
        ("提本地化", "加快本地采购比例，缩短爬坡周期。"),
        ("换市场", "把部分产能放到不受配额约束的地区。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.176, y, text, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_时间差")


def fig3():
    fig, ax = page(
        "这件事的三层含义",
        "从比价格，到比规则",
        source="来源：乘联分会数据；欧盟条例文本；公开报道整理。",
        punch="靠低价走量的阶段，到 2026 年底就算结束了。",
        foot="说明：本图为基于公开信息的定性分析。")

    columns(ax, [
        ("第一层", NAVY, "竞争力被承认",
         "· 用配额，不用关税\n"
         "· 等于承认加税挡不住\n"
         "· 一种被动的认可\n"
         "· 价格工具在混动上失效",
         "含义", "门槛从价格\n移到了规则"),
        ("第二层", TEAL, "拼的不再是车",
         "· 能不能在当地造\n"
         "· 能不能拿原产资格\n"
         "· 能不能分到配额\n"
         "· 三条都不在车里",
         "含义", "产品力之外\n多一道合规力"),
        ("第三层", RED, "小品牌窗口在关",
         "· 配额统筹发放\n"
         "· 向高毛利车型倾斜\n"
         "· 向有本地产能的企业倾斜\n"
         "· 前五家已占八成",
         "含义", "集中还会继续\n而且更快"),
    ], y=0.355, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三层含义")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
