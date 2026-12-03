# -*- coding: utf-8 -*-
"""
《十五五要让人多花钱，靠的不是促销》配套图表

事实口径（国家发改委、商务部就《扩大消费「十五五」规划》答记者问，2026-12）：
  · 社零总额达 60 万亿元左右；居民消费率明显提高；服务性消费占比稳步提高。
  · 3 大部分、6 方面、28 条重点任务；9 个专栏。
  · 消费能力：高质量充分就业、居民收入增长与经济增长同步、社会保障更优化。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "三个目标",
        "规模、比例、结构",
        source="来源：《扩大消费「十五五」规划》答记者问（2026-12）。60 万亿为目标值，非已实现。",
        punch="关键不在「卖多少」，在「敢不敢花」。",
        foot="事实来源：社零 60 万亿元左右；居民消费率明显提高；服务性消费占比稳步提高。")

    kpi_row(ax, [
        ("社零总额", "60 万亿", "左右（目标）", NAVY),
        ("居民消费率", "明显提高", "消费占 GDP 比重", TEAL),
        ("服务性消费", "占比提高", "占居民人均消费支出", RED),
    ], x0=0.045, y=0.575, w_each=0.283, h=0.145, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.190, LIGHT, face="white")
    ax.text(0.068, 0.462, "为什么不能靠发券", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.442, 0.442], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("解决的是", "「这次买不买」，不是「敢不敢花」。"),
        ("真正卡住的是", "收入稳不稳、万一出事怎么办、买了值不值。"),
        ("所以规划", "把「消费能力」单列一块，讲就业、收入、社保。"),
    ]
    y = 0.405
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.200, y, text, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图1_三个目标")


def fig2():
    fig, ax = page(
        "三个支点",
        "收入、保障、供给",
        source="来源：《扩大消费「十五五」规划》答记者问。",
        punch="社保确定性提高一点，释放的消费可能比发券多得多。",
        foot="说明：「预防性储蓄」为经济学通行解释，非规划原文表述。")

    columns(ax, [
        ("收入", NAVY, "消费的基础",
         "· 高质量充分就业\n"
         "· 居民收入增长与经济增长同步\n"
         "· 没有捷径，只能靠就业与效率",
         "作用", "直接决定「能花多少」。"),
        ("保障与供给", TEAL, "决定「敢不敢花」",
         "· 社会保障更优化、更可持续\n"
         "· 降低医疗、养老、教育的不确定\n"
         "· 商品与服务质量提升，供需适配",
         "作用", "降低预防性储蓄，\n让存款变成消费。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图2_三个支点")


def fig3():
    fig, ax = page(
        "9 个专栏里，五个方向值得看",
        "共同点是「服务」，不是单纯卖货",
        source="来源：《扩大消费「十五五」规划》。具体内容以规划全文为准。",
        punch="未来消费的增量，更多来自服务。",
        foot="说明：本图列举五个方向，不代表 9 个专栏的完整清单。")

    rows = [
        ("银发经济", "医疗、照护、旅游、适老化改造", SLATE),
        ("育儿产品和服务", "托育、母婴产品、儿童医疗", TEAL),
        ("文化和旅游", "服务消费最大一块，带动就业最多", NAVY),
        ("健康消费", "体检、康复、营养、健身", SLATE),
        ("汽车消费", "大宗消费支柱，以旧换新与后市场", RED),
    ]
    y = 0.715
    for name, note, color in rows:
        card(ax, 0.045, y - 0.080, 0.900, 0.086, color, lw=1.1)
        ax.text(0.070, y - 0.037, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.280, y - 0.037, note, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.092

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "促消费的本质，不是让人「想买」，是让人「敢买」。",
            fontsize=7.8, color=DARK, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图3_九个专栏的重点")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
