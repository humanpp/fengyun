# -*- coding: utf-8 -*-
"""《风机只占成本四分之一，剩下的钱花在哪》配套图表

事实口径：
  · 海上风电成本中风机设备约占四分之一；运维占建设成本 20%—30%。
  · 16MW 替代 8MW×2：单位千瓦造价降 15%—20%，用钢减约 15%，安装效率 +30%。
  · 离岸每增 10 公里，建设投资增 8%—12%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, flow, columns)


def fig1():
    fig, ax = page(
        "四分之一的设备",
        "海上风电成本的四个数",
        source="来源：中国海洋能源发展报告 2026；行业研报。",
        punch="风机便宜，只解决了四分之一的问题。",
        foot="说明：成本结构为行业通行口径，近海与深远海差异较大。")

    kpi_row(ax, [
        ("风机设备占成本", "约 1/4", "其余为非设备成本", NAVY),
        ("度电成本", "0.34—0.38 元", "2025 年全国水平", SLATE),
        ("离岸增 10 公里", "投资 +8%—12%", "送出与施工同步上升", RED),
        ("运维占建设成本", "20%—30%", "远高于陆上风电", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么降本总是不如预期", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("设备降了", "风机大型化确实便宜了，但那只占成本的约四分之一。"),
        ("非设备没降", "基础、海缆、安装船、运维，这四块加起来是四分之三。"),
        ("最难的一段", "送出通道与消纳的沉没成本，大型化消化不了。"),
        ("一句话", "降本从「制造业的问题」，变成了「基础设施的问题」。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四分之一的设备")


def fig2():
    fig, ax = page(
        "成本四段",
        "一个海上风电场的钱花在哪",
        source="来源：中国海洋能源发展报告 2026；行业研报 2026。",
        punch="大型化省的是「机位数量」，所以它降的是非设备成本。",
        foot="说明：各段占比随场址条件变化，此处为结构示意。")

    flow(ax, [
        ("风机设备", "约占总成本\n四分之一", NAVY),
        ("基础与施工", "单桩、导管架\n打桩与吊装", RED),
        ("海缆与送出", "场内集电\n送出与升压站", SLATE),
        ("运维", "占建设成本\n20%—30%", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "大型化到底省了什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("机位减半", "一台 16 兆瓦替两台 8 兆瓦，基础桩少打一根、海缆少铺一路。"),
        ("效率提升", "安装效率提升约 30%，因为少占用一次船和一次天气窗口。"),
        ("用钢减少", "基础用钢量减少约 15%，单位千瓦造价降 15%—20%。"),
        ("一句话", "在海上的成本结构里，「窗口」是最贵的东西。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_成本四段")


def fig3():
    fig, ax = page(
        "三块压不动",
        "非设备成本里的硬约束",
        source="来源：中国海洋能源发展报告 2026；深远海风电安装船队研究 2026。",
        punch="一条船不够，整个行业的降本节奏就慢一拍。",
        foot="说明：造价与占比为行业公开口径，项目间差异较大。")

    columns(ax, [
        ("距离", NAVY, "送出与窗口",
         "离岸每增 10 公里\n投资增 8%—12%\n海缆更长\n窗口更短\n送出设施占比更高",
         "深远海的核心成本", "换流站单列\n不摊到风机"),
        ("船", RED, "装不出来的产能",
         "第四代安装船\n3—5 亿美元一艘\n打桩船十几亿元一条\n全国数量有限\n工期排不开只能等",
         "最难扩的一块", "在海上\n等就是钱"),
        ("运维", TEAL, "长期的那笔账",
         "占建设成本 20%—30%\n出海要船要人\n要天气窗口\n技术人员供给不足",
         "一半利润在这里", "建设期少干活\n运维期少出事"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三块压不动")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
