# -*- coding: utf-8 -*-
"""《几内亚铝土矿喊了一年配额，中国港口还堆着 3,441 万吨》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "政策喊了一年，量还在涨",
        "几内亚铝土矿的四个数",
        source="来源：Mysteel（2026-11）、五矿期货、中研网（2026-11）。",
        punch="卖方喊限供，买方有库存，价格就横住了。",
        foot="说明：发运与库存为 2026 年年内数据，价格取 45/3 标准品位。")

    kpi_row(ax, [
        ("发运至中国", "1.55 亿吨", "截至 11 月 13 日，+19.08%", TEAL),
        ("现货价格", "70—72 美元", "干吨，下半年横盘", NAVY),
        ("港口库存", "3,441 万吨", "铝土矿，仍在累库", SLATE),
        ("对外依存度", "超 70%", "几内亚占约 74%", RED),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么涨不动", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("库存", "长单保供充足的氧化铝厂，矿石库存可长达 6—7 个月"),
        ("预期", "市场预期 2026 年出口上限 1.5 亿吨，较 1.83 亿吨减 18%"),
        ("现实", "政策从 3 月说到 11 月，至今未落地"),
        ("推手", "年内价格反弹主要来自海运费，不是配额预期"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "1.5 亿吨与 1.83 亿吨",
        "配额如果落地，少约 3,300 万吨",
        source="来源：Mysteel（2026-11）；2026 年上限为市场预期。",
        punch="最可能的不是硬断供，是贵一点。",
        foot="说明：2026 年上限为预期口径，尚未落地；发运为截至 11 月 13 日累计。")

    vbars(ax, [
        ("2025 实际\n（亿吨）", 1.83, SLATE),
        ("2026 预期限额\n（亿吨）", 1.50, RED),
        ("2026 已发运\n（亿吨）", 1.55, TEAL),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.135, gap=0.100,
        scale=2.0, label_size=7.8, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "若按 1.5 亿吨执行，中国到货将少约 3,300 万吨，占两成", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位亿吨：2025 年实际 1.83、2026 年预限额 1.50、年内已发运 1.55。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_配额")


def fig3():
    fig, ax = page(
        "三方角色",
        "谁在拖，谁在怕，谁在补",
        source="来源：公开资料整理。",
        punch="链条上最没有定价权的，是两头都不占的环节。",
        foot="说明：为结构性描述，不代表具体企业决策。")

    columns(ax, [
        ("几内亚", NAVY, "想涨价，不想断供",
         "喊限供、喊关税，\n\n但犹豫。\n\n硬限会打击\n本国产量与就业，\n\n还把买家推向\n澳大利亚。\n\n所以反复延期。",
         "算盘", "把溢价留下，\n不把市场让出。"),
        ("氧化铝厂", RED, "有库存，也在亏钱",
         "库存 6—7 个月，\n\n现货不慌。\n\n但产能过剩\n900 万吨以上，\n\n9 月全行业\n亏 218 元/吨。\n\n两头都不占。",
         "处境", "上游涨价\n先打到自己。"),
        ("中国矿", TEAL, "增储，但慢",
         "孝义探获\n\n1.83 亿吨，\n看似不小。\n\n但受环保、\n安监与复产\n\n节奏制约。\n\n短期补不齐。",
         "节奏", "以十年计，\n不是以季度计。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三方角色")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
