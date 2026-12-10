# -*- coding: utf-8 -*-
"""《硫酸钴一周涨 13%，三元电池为什么没涨》配套图表

事实口径（华西证券《有色-能源金属周报》2026-12-06）：
  · 电解钴 35.10 万元/吨 +2.18%；氧化钴 28.00 万 +12.00%。
  · 硫酸钴 7.75 万 +13.14%；四氧化三钴 27.495 万 +15.55%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "同样是钴，涨幅差七倍",
        "钴盐各品种一周涨幅（%）",
        source="来源：华西证券《有色-能源金属周报》2026-12-06。",
        punch="涨的不是钴的稀缺，是某几个钴盐的短缺。",
        foot="说明：周环比口径，截至 12 月 4 日。")

    hbars(ax, [
        ("四氧化三钴", 15.55, RED),
        ("硫酸钴", 13.14, RED),
        ("氧化钴", 12.00, SLATE),
        ("电解钴", 2.18, GRAY),
    ], x_right=0.780, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{:+.2f}%", label_size=8.6, value_size=9.4, scale=15.55)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "涨得最凶的，是给手机用的那个", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("四氧化三钴", "专用于钴酸锂，3C 电池正极，几乎只能用它。"),
        ("硫酸钴", "用于三元前驱体，涨幅紧随其后。"),
        ("电解钴", "金属形态，有库存与替代，涨幅最小。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.195, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_四个涨幅")


def fig2():
    fig, ax = page(
        "禁令是怎么传下来的",
        "从矿山到电池，隔了四道",
        source="来源：华西证券 2026-12-06；公开政策报道。",
        punch="上游涨 15%，下游没动，因为中间隔着长协和库存。",
        foot="说明：传导时滞为行业通行判断，具体因合同而异。")

    flow(ax, [
        ("限制出口", "全球七成钴\n在刚果（金）", RED),
        ("中间品紧", "高价小单\n开始落地", SLATE),
        ("钴盐开工低", "硫酸钴样本\n开工偏低", NAVY),
        ("下游未跟", "长协未到窗口\n库存还在用", GRAY),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "为什么三元厂不敢涨", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("份额低", "铁锂装车占 85%，三元只剩 14%，涨价就是让客户走。"),
        ("占比小", "钴在正极里只占一部分，涨 15% 摊到整车只有零点几个点。"),
        ("替代在走", "高镍降钴、回收钴，钴越贵，去钴化越快。"),
        ("结果", "三元厂选择自己消化，用技术换成本。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.172, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_禁令怎么传下来")


def fig3():
    fig, ax = page(
        "同一个原料，三种处境",
        "谁在承受钴价上涨",
        source="来源：华西证券 2026-12-06；行业研究 2026-12。",
        punch="钴酸锂最难受，因为它几乎只能用钴。",
        foot="说明：三类用途为公开信息归纳。")

    columns(ax, [
        ("钴酸锂", RED, "最直接",
         "· 手机、笔电正极\n"
         "· 几乎只能用钴\n"
         "· 换材料要变厚\n"
         "· 四氧化三钴 +15.55%\n"
         "· 只能往下传",
         "处境", "成本立刻上来\n终端未必接受\n毛利被夹住"),
        ("三元动力", NAVY, "不敢涨",
         "· 装车只占 14%\n"
         "· 上有铁锂挤压\n"
         "· 下有车企年降\n"
         "· 12 月排产环增\n"
         "· 只能自己消化",
         "处境", "订单还不错\n价格不能动\n靠高镍降本"),
        ("磁材与合金", TEAL, "量小价高",
         "· 用量不大\n"
         "· 替代方案少\n"
         "· 对价格不敏感\n"
         "· 电解钴只涨 2.18%\n"
         "· 按需采购",
         "处境", "涨得最少\n因为不是\n最紧的那档"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三种处境")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
