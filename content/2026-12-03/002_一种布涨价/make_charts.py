# -*- coding: utf-8 -*-
"""《一种布，薄的那款涨价比厚的快一倍》配套图表

事实口径（陆家嘴财经早餐 2026-12-03 引述上市公司确认）：
  · 电子布 12 月涨价落地，厚薄布价差持续扩大。
  · 厚布 12 月涨幅 1.5 元/米以下（此前连续三个月每月 1.5 元/米）。
  · 薄布 12 月涨幅 3 元/米（此前月涨幅 2.5 元/米）。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "薄布涨 3 元，厚布不到 1.5 元",
        "12 月电子布涨幅对比",
        source="来源：陆家嘴财经早餐 2026-12-03 引述上市公司确认。为单月涨幅。",
        punch="本质是「高端紧缺、低端平稳」的差别。",
        foot="事实来源：薄布 3 元/米（此前 2.5 元）；厚布 1.5 元/米以下（此前连续三月 1.5 元）。")

    card(ax, 0.045, 0.470, 0.400, 0.200, RED, lw=1.3)
    ax.text(0.070, 0.628, "薄布（高频高速用）", fontsize=8.4, color=RED,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.070, 0.565, "3 元/米", fontsize=24.0, color=RED, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.070, 0.505, "此前月涨幅 2.5 元，加速", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.545, 0.470, 0.400, 0.200, SLATE, lw=1.3)
    ax.text(0.570, 0.628, "厚布（常规电路板用）", fontsize=8.4, color=SLATE,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.570, 0.565, "<1.5 元/米", fontsize=22.0, color=SLATE, weight="bold",
            ha="left", va="center", zorder=7)
    ax.text(0.570, 0.505, "此前连续三月每月 1.5 元", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.045, 0.300, 0.900, 0.135, LIGHT, face="white")
    ax.text(0.068, 0.400, "两种涨价的动力不同", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.358, "薄布是需求拉动——AI 服务器对低介电材料的需求在涨；厚布是成本推动，涨幅已在收窄。",
            fontsize=7.5, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.320, "性质不同，持续性也不同。",
            fontsize=7.8, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_两种布")


def fig2():
    fig, ax = page(
        "薄布用在哪，决定它为什么贵",
        "一条从布到服务器的链",
        source="来源：行业通行表述。产品分级以企业技术规格为准。",
        punch="能做低介电布的人少，需求又在涨。",
        foot="说明：本图为应用场景的区分，不代表具体产品的价格与性能。")

    flow(ax, [
        ("电子布", "玻璃纤维织成\n厚薄分级", GRAY),
        ("覆铜板", "浸树脂压铜箔\n按性能分级", SLATE),
        ("电路板", "高多层、高频高速\n层数越多越要薄", NAVY),
        ("AI 服务器", "单机用量是\n普通服务器数倍", RED),
    ], y=0.590, x0=0.045, w=0.209, h=0.140, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "三个不涨不行的理由", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("需求在扩", "AI 服务器、交换机、数据中心，都在拉高端电路板。"),
        ("供给扩得慢", "池窑产线投资大、周期长，高端布良率爬坡慢。"),
        ("产能往高端挪", "同一条线做高端布毛利更高，常规布供给反而更紧。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_为什么薄布涨得凶")


def fig3():
    fig, ax = page(
        "涨价怎么往下传",
        "同一件事，四个环节四种感受",
        source="来源：基于产业链结构的分析。",
        punch="做 AI 供应链的能转嫁，做消费电子的只能自己扛。",
        foot="说明：本图为传导机制的定性分析，不含成本占比数据。")

    columns(ax, [
        ("能转嫁的环节", NAVY, "议价能力强",
         "· 覆铜板厂：随行就市提价\n"
         "· 服务器厂：下游是企业与运营商\n"
         "· 通信设备厂：对成本敏感度较低\n"
         "· 涨价可以向下传导",
         "结果", "成本压力被转移，\n自身毛利影响有限。"),
        ("难转嫁的环节", RED, "议价能力弱",
         "· 消费电子：手机、电脑、家电\n"
         "· 消费者对价格高度敏感\n"
         "· 厂家只能自己消化\n"
         "· 或通过降配平衡成本",
         "结果", "同一次涨价，\n感受完全不同。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图3_涨价的传导链")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
