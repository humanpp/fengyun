# -*- coding: utf-8 -*-
"""《配额收紧的消息，只让不锈钢价涨了一天》配套图表

事实口径（Mysteel 2026-12-04）：
  · 2026 实际配额 2.9 亿吨；预计产量 2.65 亿吨；2027 目标 2.25—2.5 亿吨。
  · 12 月 43 家钢厂排产 360.91 万吨（+1.6%）；库存 102.41 万吨（-2.12%）。
  · 300 系库存 +0.10%、200 系 -3.67%、400 系 -6.25%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "配额从 2.9 亿降到 2.5 亿",
        "印尼镍矿：配额与产量的四个数（亿吨）",
        source="来源：印尼能矿部，经我的钢铁网（Mysteel）2026-12-04 报道。",
        punch="配额 2.9 亿，实际只挖了 2.65 亿——今年的额度本来就没用完。",
        foot="说明：配额与产量口径不同，减量对比需以产量为准。")

    hbars(ax, [
        ("2026 实际配额", 2.90, SLATE),
        ("2026 预计产量", 2.65, NAVY),
        ("2027 目标上限", 2.50, TEAL),
        ("2027 目标下限", 2.25, RED),
    ], x_right=0.800, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{:.2f}", label_size=8.6, value_size=10.0, scale=2.90)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.427, "看起来减 4000 万吨，实际减约 1500 万吨",
            fontsize=8.6, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.409, 0.409], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.371, "印尼的意图是「稳价」，不是「制造短缺」：希望镍价回升至 18000—19000 美元/吨。",
            fontsize=7.7, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.323, "托底能托住价，但托不出趋势。",
            fontsize=7.9, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_配额")


def fig2():
    fig, ax = page(
        "为什么只值一天",
        "矿在喊少，钢在加班",
        source="来源：Mysteel 2026-12-04；印尼能矿部公开表述。",
        punch="上游喊缺，下游增产，市场当然不信。",
        foot="说明：排产为计划值，实际产量可能调整。")

    flow(ax, [
        ("配额收紧", "2027 降至\n2.25—2.5 亿吨", RED),
        ("冶炼未减", "印尼冶炼端\n未见实质减产", SLATE),
        ("排产反增", "12 月 360.91 万吨\n环比 +1.6%", NAVY),
        ("价强量弱", "涨一天\n成交跟不上", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "三个「增」压住了价格", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("排产增", "43 家钢厂 12 月排产 360.91 万吨，同比 +10.7%。"),
        ("到货增", "11 月末至 12 月初海运到货维持偏高水平。"),
        ("库存增", "300 系库存周环比 +0.10%，最该去库的品种在增。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.146, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_为什么只涨一天")


def fig3():
    fig, ax = page(
        "总量在降，含镍的在增",
        "不锈钢社会库存分系别（周环比）",
        source="来源：Mysteel，截至 2026-12-03，全国 89 仓库口径。",
        punch="市场在交易「未来会缺」，但仓库里现在不缺。",
        foot="说明：总库存 102.41 万吨、周环比 -2.12%，连续三周下降。")

    columns(ax, [
        ("总量", NAVY, "102.41 万吨",
         "· 周环比 -2.12%\n"
         "· 连续三周下降\n"
         "· 对价格有托底作用",
         "方向", "看起来\n在去库"),
        ("300 系", RED, "+0.10%",
         "· 60.92 万吨\n"
         "· 含镍的一系\n"
         "· 库存反而微增",
         "方向", "最该去库的\n却在增"),
        ("200 / 400 系", TEAL, "-3.67% / -6.25%",
         "· 200 系 16.99 万吨\n"
         "· 400 系 24.51 万吨\n"
         "· 贡献了主要降幅",
         "方向", "降的不是\n含镍品种"),
    ], y=0.355, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_库存分化")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
