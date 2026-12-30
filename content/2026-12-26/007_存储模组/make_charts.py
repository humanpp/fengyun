# -*- coding: utf-8 -*-
"""《三家深圳存储厂囤了240亿存货，闪存现货跌了一半》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "闪存跌价：库存、价格与利润",
        source="来源：经济观察报（2026-12-25，援引集邦咨询、美银证券）。",
        punch="闪存在去库存，内存在抢产能。",
        foot="说明：存货为 2026 年 9 月末合并口径；价格为机构调查口径。")

    kpi_row(ax, [
        ("三家模组厂存货", "240 亿元+", "9 月末，较 2025 年末增一倍多", RED),
        ("闪存晶圆现货", "9.375 美元", "12 月 14 日当周，较高点不到一半", NAVY),
        ("周跌幅", "-20.46%", "截至 12 月 7 日当周", SLATE),
        ("佰维 Q3 净利", "-62%", "环比下降约 62%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "现货跌、合约高的反差", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("现货", "截至 12 月 14 日当周 512Gb 闪存晶圆 9.375 美元，跌 6.89%"),
        ("合约", "美银证券 12 月 11 日研报：同规格合约价约 24.45 美元，两倍多"),
        ("存货", "江波龙、德明利、佰维存储 9 月末存货均超 240 亿元，比去年多一倍"),
        ("利润", "江波龙 Q3 净利 67.15→37.45 亿元；佰维 Q3 净利环比 -62%"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "现货与合约",
        "同规格闪存晶圆：现货价 vs 合约价（美元）",
        source="来源：经济观察报（2026-12-25，援引集邦咨询、美银证券）。",
        punch="现货 9.375 美元，合约 24.45 美元。",
        foot="说明：现货为渠道行情，合约为原厂与大客户协议价，两者口径不同。")

    vbars(ax, [
        ("现货（12 月 14 日当周）", 9.375, RED),
        ("合约（美银证券 12 月 11 日）", 24.45, NAVY),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.240, gap=0.180,
        scale=24.45, label_size=7.8, value_size=11.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "现货 9.375 美元，合约 24.45 美元，是现货的两倍多",
            fontsize=8.4, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "集邦咨询：截至 12 月 14 日当周，512Gb 闪存晶圆现货均价 9.375 美元、周跌 6.89%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_现货与合约")


def fig3():
    fig, ax = page(
        "三层账",
        "原厂、模组厂、下游：谁库存低、谁存货高",
        source="来源：经济观察报（2026-12-25，援引集邦咨询、美银证券）。",
        punch="涨价时存货是浮盈，跌价时存货是浮亏。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("原厂", NAVY, "库存仍低",
         "2025 年底以来\n连续上调报价；\n到 2026 年底\n原厂整体库存\n仍很低；11 月\n底闪存合约价\n首次全面下跌；\n集邦预计 2027\n年转供过于求。",
         "库存在低", "合约价滞后"),
        ("模组厂", RED, "240 亿元+",
         "江波龙、德明利、\n佰维存储 9 月末\n存货均超 240\n亿元，较 2025\n年末增一倍多；\n江波龙 Q3 净利\n67.15→37.45\n亿元；佰维 Q3\n净利环比 -62%。",
         "存货压着", "现金流吃紧"),
        ("下游", TEAL, "57.7%",
         "手机、消费电子\n库存够到年底；\n部分客户取消\n新项目；PC 入门\n固态硬盘由\n512 吉字节降至\n256 吉字节；\n2027 年服务器\n占闪存消耗 57.7%。",
         "在降配", "企业级仍强"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
