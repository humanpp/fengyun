# -*- coding: utf-8 -*-
"""
《储能要装到 3 亿千瓦，但难点不在装》配套图表

事实口径：
  · 新型储能"十五五"实施方案：2030 年装机 3 亿千瓦、平均时长约 3 小时。
  · 截至 2026-09 底已投运 1.67 亿千瓦、同比 +63%（国家能源局）。
  · 云南丽江华坪宝华储能电站 2026-11-28 并网：100MW/400MWh，构网型全钒液流，
    年调节 2.6 亿度、相当于 12 万居民全年用电。
  · 敦煌 200MW 电网侧、全国最大铁铬液流示范电站同期并网。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, hbars)


def fig1():
    fig, ax = page(
        "从 1.67 亿，到 3 亿千瓦",
        "新型储能装机：现状与 2030 年目标",
        source="来源：国家能源局数据（截至 2026-09 底）；"
               "目标据新型储能「十五五」实施方案。",
        punch="装上去，和用起来，是两件事。",
        foot="事实来源：已投运 1.67 亿千瓦（同比 +63%）；2030 年目标 3 亿千瓦、"
             "平均时长约 3 小时。")

    hbars(ax, [
        ("2030 年目标", 3.0, NAVY),
        ("已投运（2026.09）", 1.67, TEAL),
    ], x_right=0.780, y_top=0.650, step=0.130, bar_h=0.080,
        value_fmt="{:.2f} 亿千瓦", label_size=8.8, value_size=10.0, scale=3.0)

    card(ax, 0.045, 0.300, 0.900, 0.180, LIGHT, face="white")
    ax.text(0.068, 0.455, "换个说法：3 亿千瓦 × 3 小时", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.435, 0.435], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.398, "约 9 亿度电，相当于 450 万户家庭一个月用电。",
            fontsize=8.0, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.355, "但占全社会用电量仅万分之一——它的价值不在电量，在功率。",
            fontsize=8.0, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_从一亿六千七到三亿")


def fig2():
    fig, ax = page(
        "三条技术路线，两种分工",
        "锂电做短时高频，液流做长时低频",
        source="来源：2026-11-28 前后三个并网项目的公开报道。",
        punch="储能时长越长，液流的成本优势越明显。",
        foot="说明：成本与技术特性为行业通行表述，具体项目的经济性取决于当地价差与调用频次。")

    columns(ax, [
        ("锂电储能", NAVY, "短时、高频",
         "· 成本低、产业链成熟、响应快\n"
         "· 适合 2 小时以内场景\n"
         "· 敦煌 200MW 电网侧项目并网\n"
         "· 扩容靠多堆电芯",
         "位置", "当前的主力，\n装机占比最高。"),
        ("液流电池", TEAL, "长时、低频",
         "· 安全更高、循环寿命更久\n"
         "· 扩容只需加大电解液储罐\n"
         "· 全钒：云南 100MW/400MWh 并网\n"
         "· 铁铬：全国最大示范电站并网",
         "位置", "长时储能的选项，\n成本仍是主要制约。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图2_三条技术路线")


def fig3():
    fig, ax = page(
        "从「装」到「用」",
        "重心的转移，意味着考核标准要变",
        source="来源：新型储能「十五五」实施方案相关表述与公开报道。",
        punch="装机量是看得见的政绩，调用率是看不见的效率。",
        foot="说明：本图为政策重心的归纳，不代表任何地区的实际考核安排。")

    flow(ax, [
        ("过去", "拼装机量\n装了就完成", GRAY),
        ("现在", "拼被电网\n高效调用", NAVY),
        ("要理顺", "谁调、按什么价调\n调多少算合理", RED),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "装得多、用得少，三个原因", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("收益机制", "峰谷价差、辅助服务、容量补偿各地节奏不一，机制不清就不敢用。"),
        ("调度方式", "有的电站一年只被调用几十次，大部分时间待机。"),
        ("安全顾虑", "锂电储能出过事故，部分地方宁可不用。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图3_从装到用")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
