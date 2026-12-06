# -*- coding: utf-8 -*-
"""《日熔量砍掉 24%，玻璃价格才回到 11 块 5》配套图表

事实口径（交银国际 2026-12-03；隆众/我的钢铁网 2026-12-04）：
  · 2.0mm 光伏玻璃 11 元（2025 底）→ 8.5 元（2026 年 6—7 月）→ 11.5 元（11 月）。
  · 国内日熔量 8.8 万吨 → 6.7 万吨（-24%），两轮减产，龙头冷修 2000 吨。
  · 12 月组件产量较 11 月降 2GW 以上；多晶硅库存 57 万吨以上。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "一年走了一个 V",
        "2.0 毫米光伏玻璃价格（元/平方米）",
        source="来源：交银国际 2026-12-03；隆众资讯 2026-12-04。",
        punch="砍掉 24% 的产能，换回 4.5% 的涨价。",
        foot="说明：为国内主流成交价，含税，不含运费。")

    hbars(ax, [
        ("2025 年底", 11.0, GRAY),
        ("2026 年 6—7 月", 8.5, RED),
        ("2026 年 11 月", 11.5, NAVY),
    ], x_right=0.790, y_top=0.740, step=0.100, bar_h=0.060,
        value_fmt="{:.1f} 元", label_size=8.6, value_size=10.0, scale=11.5)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "价格回来了，产能没回来", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("日熔量", "8.8 万吨降到 6.7 万吨，减 24%。"),
        ("两轮冷修", "7 月以来两轮减产，龙头停 2000 吨。"),
        ("第三轮", "仍在讨论，落地与否决定还有没有空间。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_玻璃价格的V")


def fig2():
    fig, ax = page(
        "减产换来的只是止跌",
        "供给砍了四分之一，需求也在退",
        source="来源：交银国际 2026-12-03；集邦咨询 2026-12-03；同花顺财经 2026-11-30。",
        punch="玻璃是辅材，组件不涨价，玻璃涨不动。",
        foot="说明：需求端为 12 月排产与库存的公开口径。")

    flow(ax, [
        ("8.8 万吨", "2025 年底\n全国日熔量", GRAY),
        ("两轮冷修", "龙头停 2000 吨\n第三轮在谈", RED),
        ("6.7 万吨", "减 24%\n等于退出", NAVY),
        ("11.5 元", "报价回到\n年内新高", TEAL),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "需求端的三条坏消息", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("组件排产", "12 月产量较 11 月降 2GW 以上。"),
        ("多晶硅", "库存 57 万吨以上，成交鲜少、库存反增。"),
        ("硅片", "库存 28GW 左右，还在小幅上升。"),
        ("组件价格", "210R 周均价 0.702 元/瓦，环比 -1.11%。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.175, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_减产怎么砍")


def fig3():
    fig, ax = page(
        "三本账，三种处境",
        "同一轮减产，谁付了什么",
        source="来源：隆众资讯 2026-12-04；交银国际 2026-12-03。",
        punch="停掉的窑炉，很多不会再点回来。",
        foot="说明：冷修重启成本为行业通行量级，非具体企业数据。")

    columns(ax, [
        ("龙头", NAVY, "停线保价",
         "· 冷修 2000 吨\n"
         "· 报价跟到 11.5 元\n"
         "· 库存压到年内低位\n"
         "· 海外产能 5800 吨/日\n"
         "· 海外价格更高",
         "代价", "几十亿投资\n变成沉没成本\n班组要重新安排"),
        ("三线", RED, "以价换量",
         "· 报价仍守 11 元\n"
         "· 主打现款结算\n"
         "· 小幅让利走货\n"
         "· 不跟进主流高价\n"
         "· 价差持续存在",
         "处境", "涨价轮不到\n份额不能丢\n两头受挤"),
        ("海外", TEAL, "新增在这边",
         "· 印尼二期 1200 吨点火\n"
         "· 海外产能日益稀缺\n"
         "· 价格远高于国内\n"
         "· 配套海外组件厂\n"
         "· 规避关税与壁垒",
         "结果", "国内减的量\n在海外补回来\n赚的是差价"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三本账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
