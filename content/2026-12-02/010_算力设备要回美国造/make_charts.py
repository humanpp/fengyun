# -*- coding: utf-8 -*-
"""《5000 亿美元的算力设备，要回美国造》配套图表

事实口径（英伟达 GTC 2026-12-01，经芯智讯 2026-12-02 报道）：
  · 与 Amkor、Corning、美光、Lumentum、TI、台积电、纬创等扩大美国本土生产。
  · 计划在美国生产价值最高 5000 亿美元的先进计算基础设施。
  · 预计 2026 年美国数据中心投资支持超 30 万个制造业岗位。
  · 富士康在休斯敦生产模块化 AI 工厂集装箱，运抵后最快 14 天部署，2027 年初推出。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "三个数字",
        "计划上限、预计岗位、部署速度",
        source="来源：英伟达 GTC 2026-12-01，经芯智讯报道。5000 亿为计划上限，非当期投资。",
        punch="不只是把芯片厂搬回美国，是把整套「造算力」的链条搬回去。",
        foot="事实来源：计划生产价值最高 5000 亿美元；预计支持超 30 万岗位；最快 14 天部署。")

    kpi_row(ax, [
        ("生产价值上限", "5000 亿", "美元（计划）", NAVY),
        ("预计支持岗位", "30 万+", "美国制造业", TEAL),
        ("部署速度", "14 天", "场地就绪后最快", RED),
    ], x0=0.045, y=0.575, w_each=0.283, h=0.145, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.190, LIGHT, face="white")
    ax.text(0.068, 0.462, "模块化改变了什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.442, 0.442], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.402, "过去：征地、建厂房、装机、布线、调试——通常一到两年。",
            fontsize=7.7, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.362, "现在：算力做成标准集装箱，工厂里集成测试，到场接电接网即用。",
            fontsize=7.7, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.320, "意义在「速度」——在 AI 竞赛里，谁先把算力投用，谁先拿到结果。",
            fontsize=7.7, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_三个数字")


def fig2():
    fig, ax = page(
        "为什么要回美国",
        "三个推力，三个难点",
        source="来源：基于公开信息的产业分析。",
        punch="回流不是一个开关，是一个长期过程。",
        foot="说明：本图为动因与难点的定性分析，不含成本对比数据。")

    flow(ax, [
        ("政策推动", "补贴与税收优惠\n鼓励先进制造回流", NAVY),
        ("供应链安全", "产能高度集中东亚\n需要分散风险", TEAL),
        ("靠近客户", "本土生产、本土交付\n缩短周期", SLATE),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "但难点也很实在", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("成本更高", "人工、能源、配套，都高于亚洲。"),
        ("工人不足", "熟练技工缺口——这也是为什么强调「30 万个岗位」。"),
        ("链条不全", "很多零部件仍需进口，短期难以自给。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_为什么回美国")


def fig3():
    fig, ax = page(
        "对中国的四层含义",
        "竞争、分流、机会、启示",
        source="来源：基于公开信息的产业推演。",
        punch="算力设备正在从「全球分工」走向「区域自给」。",
        foot="说明：本图为影响的定性分析，不构成对任何地区的评价。")

    rows = [
        ("竞争更直接", "美国本土产能提升，降低对外部供应的依赖。", RED),
        ("供应链分流", "部分组装与配套环节可能转移到美国或第三国。", SLATE),
        ("仍有空间", "配套、成本、工程效率的优势，短期难以被替代。", TEAL),
        ("模块化启示", "把复杂系统做成标准单元、快速部署，值得参考。", NAVY),
    ]
    y = 0.700
    for name, note, color in rows:
        card(ax, 0.045, y - 0.090, 0.900, 0.100, color, lw=1.1)
        ax.text(0.070, y - 0.040, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.220, y - 0.040, note, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.112

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "算力正在变成「基础设施」——而基础设施的特点，是各国都想自己掌握。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_对中国的含义")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
