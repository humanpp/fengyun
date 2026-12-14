# -*- coding: utf-8 -*-
"""《一瓦硅料 8 分钱，做成组件卖 7 毛，钱去哪了》配套图表

事实口径：
  · 2026-11 下旬：硅料约 0.087 元/瓦、硅片约 0.125 元/瓦、电池片 0.285 元/瓦、组件 0.70 元/瓦。
  · 系统造价：集中式 2.0—3.1 元/瓦，分布式 1.9—2.9 元/瓦。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, hbars, columns)


def fig1():
    fig, ax = page(
        "一条八分到七毛的线",
        "光伏四个环节的单瓦价格（元/瓦）",
        source="来源：2026 年光伏发电单瓦价格及成本构成解析，经人人文库 2026 引述。",
        punch="中间那 6 毛，是加工成本，不是利润。",
        foot="说明：按多晶硅 2.6 克/瓦、硅片 7.2 瓦/片折算，不可直接相减。")

    kpi_row(ax, [
        ("硅料", "0.087 元", "贴近现金成本", NAVY),
        ("硅片", "0.125 元", "微利", SLATE),
        ("电池片", "0.285 元", "亏损", RED),
        ("组件", "0.70 元", "盈亏平衡", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "四个环节，没有一个是赚钱的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("0.087 → 0.125", "切片损耗、金刚线、坩埚、电费。"),
        ("0.125 → 0.285", "银浆、靶材、化学品、扩散炉。"),
        ("0.285 → 0.70", "玻璃、胶膜、边框、焊带、层压。"),
        ("一句话", "价值增量等于加工成本，可省的那部分已经省完了。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.212, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_一条八分到七毛的线")


def fig2():
    fig, ax = page(
        "四个环节的单瓦价",
        "同一把尺子上量出来的阶梯（元/瓦）",
        source="来源：2026 年光伏发电单瓦价格及成本构成解析，2026-11 下旬。",
        punch="从 0.087 到 0.70，最陡的两级在电池和组件。",
        foot="说明：折算系数不同，价格为各环节自身口径，不可相加。")

    hbars(ax, [
        ("硅料", 0.087, GRAY),
        ("硅片", 0.125, SLATE),
        ("电池片", 0.285, NAVY),
        ("组件", 0.700, RED),
    ], x_right=0.800, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{:.3f}", label_size=8.6, value_size=9.4, scale=0.70)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "为什么竞争总围绕加工费", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("原料只占 8 分", "硅料在组件价格里的占比很小，剩下的都在加工里。"),
        ("加工可复制", "切片、电池、组件三段，设备能买、工艺能学。"),
        ("结果", "价格战打的不是成本，是谁能亏得更久。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.212, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_四个环节的单瓦价")


def fig3():
    fig, ax = page(
        "三段加工",
        "每一段在做什么，赚不赚钱",
        source="来源：2026 年光伏发电单瓦价格及成本构成解析，2026-11。",
        punch="六个环节、四个不赚钱，利润被磨到接近零。",
        foot="说明：盈利状态为 2026 年 11 月下旬的行业口径，企业间差异较大。")

    columns(ax, [
        ("硅片", SLATE, "0.125 元/瓦",
         "微利状态\n切片损耗与电费是大头\n金刚线越细损耗越小\n库存是价格的先行指标\n8 月库存降到 25GW",
         "靠良率挣钱", "薄片化与\n细线化"),
        ("电池片", NAVY, "0.285 元/瓦",
         "亏损状态\n银浆是最大单项\n效率每提一点就多卖钱\n但溢价半年被抹平\n技术领先守不住",
         "亏得最直接", "价格的\n最薄一环"),
        ("组件", RED, "0.70 元/瓦",
         "盈亏平衡\n辅材占大头\n玻璃胶膜边框焊带\n品牌与渠道溢价有限\n招标价低者得",
         "贴着成本线走", "只占系统\n三分之一"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三段加工")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
