# -*- coding: utf-8 -*-
"""《全球新船订单，四分之三流向中国船厂》配套图表

事实口径（克拉克森、Mysteel 船舶月报 2026-11；海关总署）：
  · 1—10 月中国新签 2342 艘、6162.8 万 CGT、占全球 75.89%；韩国 14.78%、日本 3.02%。
  · 手持订单（11-08）中国 6212 艘、1.5817 亿 CGT（艘 72.74%、CGT 68.92%）。
  · 10 月全球新签 169 艘、483.7 万 CGT，环比 -54.49%（年内最低），同比 CGT +17.12%。
  · 油轮订单 707 艘、+121%；BDTI 年初至今 +285.22%；84% 在役船需改造。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "四分之三的新船订单",
        "1—10 月各国船厂新签订单份额（按修正总吨）",
        source="来源：克拉克森，经 Mysteel 船舶行业月报 2026-11 引用。",
        punch="不是偶然，是产能、配套、交付能力共同撑起来的。",
        foot="事实来源：中国 75.89%、韩国 14.78%、日本 3.02%（CGT 口径）。")

    hbars(ax, [
        ("中国", 75.89, NAVY),
        ("韩国", 14.78, SLATE),
        ("日本", 3.02, GRAY),
    ], x_right=0.800, y_top=0.712, step=0.100, bar_h=0.064,
        value_fmt="{:.2f}%", label_size=8.6, value_size=10.0, scale=75.89)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.432, "手持订单更能说明问题", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.414, 0.414], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.378, "截至 11 月 8 日，中国船厂手持 6212 艘、1.5817 亿 CGT，",
            fontsize=7.7, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.342, "艘数占全球 72.74%、CGT 占 68.92%——泊位排到几年之后。",
            fontsize=7.7, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_四分之三")


def fig2():
    fig, ax = page(
        "两个不太和谐的数字",
        "一个是订单腰斩，一个是钢板跌价",
        source="来源：克拉克森、Mysteel 2026-11 月报。",
        punch="「售价涨、成本跌」是制造业最舒服的状态，但要看能持续多久。",
        foot="说明：单月订单波动大，不宜以单月推断趋势。")

    columns(ax, [
        ("订单腰斩", RED, "10 月环比 -54.49%",
         "· 全球新签 169 艘、483.7 万 CGT\n"
         "· 年内单月最低\n"
         "· 但同比 CGT 仍增 17.12%\n"
         "· 更像产能约束，不是需求萎缩",
         "提醒", "斜率最陡的那段，\n可能已经过去。"),
        ("钢板跌价", TEAL, "中厚板月环比 -80 元",
         "· 上海 Q235B 50mm 报 3530 元/吨\n"
         "· 全国普中板均价 3331 元/吨、-3.48%\n"
         "· 船价指数 182 → 187.2（3→10 月）\n"
         "· 售价涨、成本跌，利润改善",
         "提醒", "钢板是「反向验证」：\n跌太久说明需求没那么强。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图2_两个反差")


def fig3():
    fig, ax = page(
        "三个驱动，两种性质",
        "刚性的能撑住，周期性的会退潮",
        source="来源：克拉克森研究、Mysteel。",
        punch="84% 的在役船要改造——但这批船换完之后，需求会下来。",
        foot="说明：本图为驱动因素的定性分析。")

    flow(ax, [
        ("老船到寿", "油轮平均船龄 >14 年\n20 年以上占 21%", SLATE),
        ("环保法规", "84% 在役船需改造\n全球仅 37% 达标", NAVY),
        ("运价刺激", "BDTI 年初至今\n+285.22%", RED),
        ("订单爆发", "油轮 707 艘\n同比 +121%", TEAL),
    ], y=0.590, x0=0.045, w=0.209, h=0.145, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "对普通人的三层意义", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("就业", "焊工、装配工、涂装工需求上升，一条船背后是几十个行业。"),
        ("出口结构", "10 月出口船舶 558 艘 +27.1%，液货船当月 +84.0%。"),
        ("海运运费", "新船交付增加、运力上升，长期看会抑制运价。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_驱动与持续性")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
