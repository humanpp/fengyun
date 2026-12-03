# -*- coding: utf-8 -*-
"""
《中国大模型的调用量，是美国的 9 倍》配套图表

事实口径（OpenRouter 数据，经陆家嘴财经早餐 2026-12-01 引述）：
  · 中国大模型连续 31 周超过美国，居全球首位。
  · 最新一周调用量约为美国模型的 9 倍。
  · DeepSeek 单款模型周调用量 100 万亿 Token，超其余九款之和。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "三个数字",
        "但要先看清限定条件",
        source="来源：OpenRouter 数据，经陆家嘴财经早餐 2026-12-01 引述。"
               "仅反映该平台调用情况。",
        punch="准确说法是：在这个平台上，中国模型的调用量是美国的 9 倍。",
        foot="事实来源：连续 31 周居首；最新一周约为美国 9 倍；"
             "DeepSeek 单款 100 万亿 Token。")

    kpi_row(ax, [
        ("连续居首", "31 周", "中国模型调用量", NAVY),
        ("最新一周", "约 9 倍", "对比美国模型", RED),
        ("单款纪录", "100 万亿", "Token／周（DeepSeek）", TEAL),
    ], x0=0.045, y=0.575, w_each=0.283, h=0.145, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.190, LIGHT, face="white")
    ax.text(0.068, 0.462, "先泼一盆冷水", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.442, 0.442], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("这是什么", "第三方聚合平台上的调用量，不是全球 AI 使用量。"),
        ("缺了什么", "大厂自建 API、企业私有化部署，都不在这里。"),
        ("但有信息量", "它反映一群主动选择的开发者，用脚投票的结果。"),
    ]
    y = 0.405
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图1_三个数字")


def fig2():
    fig, ax = page(
        "调用量不等于能力强",
        "三个指标，测的是三件事",
        source="来源：基于公开信息的指标辨析。",
        punch="用小馆的客流量证明厨艺好，逻辑上不成立。",
        foot="说明：本图为指标含义的区分，不构成任何模型的排名或评价。")

    columns(ax, [
        ("调用量", NAVY, "多少人愿意来",
         "· 反映性价比与可得性\n"
         "· 受价格、开源程度影响\n"
         "· 受生态（工具、教程）影响\n"
         "· 不等于能力上限",
         "类比", "街边小馆的客流量，\n不说明厨艺更好。"),
        ("跑分与收入", SLATE, "能力与商业价值",
         "· 跑分反映能力天花板\n"
         "· 收入反映付费意愿\n"
         "· 前沿能力仍在闭源阵营\n"
         "· 三个指标不能互换",
         "提醒", "用调用量证明「更强」，\n逻辑不成立。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图2_调用量不等于能力强")


def fig3():
    fig, ax = page(
        "为什么被用得多",
        "三个原因，一个比一个实际",
        source="来源：基于公开信息的产业分析。",
        punch="不是更聪明，是更划算。",
        foot="说明：本图为原因分析，不含具体的价格与性能对比数据。")

    flow(ax, [
        ("开源", "权重可下载\n可私有部署", NAVY),
        ("便宜", "自建或低价托管\n成本优势明显", TEAL),
        ("够用", "多数场景感知不到\n与顶尖模型的差距", SLATE),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "这件事真正的含义", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("进入成本战", "上半场比「谁更聪明」，下半场比「谁更便宜、更可得」。"),
        ("开源有效", "用开源换生态，用生态换调用量，这条路径跑通了。"),
        ("天花板之争未完", "复杂推理、长任务、多模态，仍是闭源阵地。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.215, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_为什么被用得多")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
