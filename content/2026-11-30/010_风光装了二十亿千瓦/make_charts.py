# -*- coding: utf-8 -*-
"""
《风光装了 20 亿千瓦，利用小时数却在降》配套图表

事实口径（国家能源局 2026-11-25 发布，1—10 月数据）：
  · 太阳能发电装机 13.3 亿千瓦、同比 +16.3%；风电 7.1 亿千瓦、同比 +20.0%。
  · 1—10 月全国发电设备累计平均利用 2406 小时，比上年同期有所下降。
  · 新能源大规模并网对电力系统调节能力持续提出更高要求。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, hbars, kpi_row)


def fig1():
    fig, ax = page(
        "装机涨了两成，合计超 20 亿千瓦",
        "截至 2026 年 10 月底的太阳能与风电装机",
        source="来源：国家能源局 2026-11-25 发布。20.4 亿为光伏与风电之和，非全国总装机。",
        punch="装机数字是「能力」，利用小时数是「效率」。",
        foot="事实来源：太阳能 13.3 亿千瓦（+16.3%）、风电 7.1 亿千瓦（+20.0%）。")

    kpi_row(ax, [
        ("太阳能发电", "13.3 亿千瓦", "同比 +16.3%", TEAL),
        ("风电", "7.1 亿千瓦", "同比 +20.0%", NAVY),
        ("两者合计", "20.4 亿千瓦", "非全国总装机", RED),
    ], x0=0.045, y=0.575, w_each=0.283, h=0.145, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.190, LIGHT, face="white")
    ax.text(0.068, 0.462, "一个不矛盾但重要的组合", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.442, 0.442], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("装机端", "光伏 +16.3%、风电 +20.0%，增长很快。"),
        ("效率端", "1—10 月发电设备平均利用 2406 小时，同比下降。"),
        ("合起来看", "装机涨了两成，产出效率却在降。"),
    ]
    y = 0.405
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.4, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图1_二十亿千瓦")


def fig2():
    fig, ax = page(
        "为什么利用率会降",
        "一半是结构，一半是瓶颈",
        source="来源：国家能源局 2026-11-25 数据及公开解读。",
        punch="电网的调节能力，跟不上新能源的装机速度。",
        foot="说明：平均值下降很大程度上是电源结构变化的结果，不能简单解读为效率变差。")

    rows = [
        ("结构变化", "风光占比提高，平均值自然下移——这是算术结果，不是效率问题。", SLATE),
        ("资源波动", "出力取决于天气，某年风小、某年雨多，发电量差别很大。", TEAL),
        ("消纳限制", "电发出来送不出去、用不掉，只能弃风弃光，等于设备白转。", RED),
        ("空间错配", "资源好的地方需求小，需求大的地方资源有限。", NAVY),
    ]
    y = 0.690
    for name, note, color in rows:
        card(ax, 0.045, y - 0.088, 0.900, 0.098, color, lw=1.1)
        ax.text(0.070, y - 0.038, name, fontsize=8.2, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.215, y - 0.038, note, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.112

    card(ax, 0.045, 0.182, 0.900, 0.072, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "国家能源局的表述：新能源大规模并网对电力系统调节能力持续提出更高要求。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_利用率为什么降")


def fig3():
    fig, ax = page(
        "新型电力系统要补四块",
        "不是多发电，是让电「听调度」",
        source="来源：基于公开信息的机制梳理。",
        punch="过去是火电跟着需求走，现在要火电跟着新能源走。",
        foot="说明：本图为系统需求的归纳，不含具体投资规模测算。")

    flow(ax, [
        ("储能", "把多余的\n电存起来", NAVY),
        ("灵活电源", "火电、气电、抽蓄\n快速调节", TEAL),
        ("需求响应", "让用电侧\n跟着电走", SLATE),
        ("更强电网", "跨区域\n输送能力", RED),
    ], y=0.590, x0=0.045, w=0.200, h=0.140, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "对普通人的三层影响", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("电费", "居民电价由政府定价，与发电侧利用小时数无直接关系。"),
        ("系统成本", "储能、电网、火电改造的投资，最终要有人承担。"),
        ("停电风险", "传统风险是「发电不够」，新型风险是「波动太大」。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_要补四块")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
