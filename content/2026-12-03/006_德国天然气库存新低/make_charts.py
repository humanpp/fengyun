# -*- coding: utf-8 -*-
"""《德国的天然气库存，创了同期新低》配套图表

事实口径（GIE 数据，经中新经纬 2026-12-03 报道）：
  · 截至 2026-11-29：德国 52.1%、法国 66.4%、荷兰 55.1%，均低于近五年同期均值。
  · 德国库存创同期历史新低。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, hbars)


def fig1():
    fig, ax = page(
        "进入 12 月时的库存",
        "三个国家的储气库库存率（2026-11-29）",
        source="来源：欧洲天然气基础设施组织（GIE），经中新经纬 2026-12-03 报道。",
        punch="真正的冬天还没到，粮只剩一半。",
        foot="事实来源：德国 52.1%（同期历史新低）、法国 66.4%、荷兰 55.1%，均低于五年均值。")

    hbars(ax, [
        ("法国", 66.4, TEAL),
        ("荷兰", 55.1, SLATE),
        ("德国", 52.1, RED),
    ], x_right=0.760, y_top=0.712, step=0.100, bar_h=0.064,
        value_fmt="{:.1f}%", label_size=8.6, value_size=10.0, scale=66.4)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.432, "52% 的实际含义，比「还剩一半」更严峻", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.414, 0.414], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.378, "正常情况下，11 月底应在 80% 以上，为最冷的 1、2 月留足储备。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.342, "储气库靠压力采气，库存越低，采气能力越弱——低位时即使有气也抽不快。",
            fontsize=7.6, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_三个数字")


def fig2():
    fig, ax = page(
        "为什么这么低",
        "一条外部变量、一条天气、一条市场行为",
        source="来源：基于公开报道的归因分析。",
        punch="补库不足，往往不是「没气可买」，而是「不愿意在某个价位买」。",
        foot="说明：本图为原因的定性分析，不含各国具体进口与价格数据。")

    flow(ax, [
        ("LNG 供应受扰", "海运受多重制约\n到港量不稳", SLATE),
        ("冬季需求提前", "11 月气温偏低\n消耗快于往年", NAVY),
        ("补库期观望", "夏天气价偏高\n贸易商少补", RED),
    ], y=0.590, x0=0.045, w=0.260, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "对中国的两点启示", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.412, "一是「储备能力」是能源安全的基础。储气库不是摆设，是应对极端天气与供应中断的缓冲。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "二是「来源多元」比「价格便宜」更重要。单一来源的低价，在中断时毫无意义。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "中国的储气率低于欧洲，这是短板。",
            fontsize=7.8, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图2_为什么会这么低")


def fig3():
    fig, ax = page(
        "影响会传到哪",
        "四站传导",
        source="来源：基于公开信息的传导机制梳理。",
        punch="2022 年的经验是：气价暴涨时，能源密集型企业会把产能搬走，而且不一定搬回来。",
        foot="说明：本图为传导机制的定性说明，不含价格预测。")

    rows = [
        ("电价", "天然气发电占相当比重，气价涨、电价跟涨。", NAVY),
        ("工业成本", "化工、钢铁、玻璃：气既是燃料也是原料。", TEAL),
        ("居民账单", "取暖费、电费上涨，直接冲击家庭支出。", SLATE),
        ("整体通胀", "通过电费、化肥、运输传导到物价。", RED),
    ]
    y = 0.700
    for name, note, color in rows:
        card(ax, 0.045, y - 0.084, 0.900, 0.094, color, lw=1.1)
        ax.text(0.070, y - 0.040, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.200, y - 0.040, note, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.116

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "能源安全从来不是「有没有」，是「够不够撑到下一次补给」。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_传导到哪里")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
