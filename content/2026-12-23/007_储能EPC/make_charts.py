# -*- coding: utf-8 -*-
"""《储能电站一瓦时0.83元，电池只值0.34，钱被谁赚了》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "四个价",
        "从电芯到 EPC，一瓦时要花多少钱",
        source="来源：北极星储能网、储能与电力市场、同花顺（2026-12-22）。",
        punch="电池只占四成，剩下的是升压、线路、土建。",
        foot="说明：口径不同（时长、边界不一），仅作量级对照。")

    kpi_row(ax, [
        ("电芯", "0.34 元/瓦时", "储能电芯价格", NAVY),
        ("直流系统", "0.424 元/瓦时", "中车株洲所，600MWh", TEAL),
        ("2 小时系统", "0.591 元/瓦时", "华润防城港 200MWh", RED),
        ("4 小时 EPC", "0.830 元/瓦时", "吴忠 2GWh，含升压站", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "0.83 元里，电池之外还有四样", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("升压站", "330 千伏升压站：主变、开关柜、保护控制系统"),
        ("送出线路", "一回 330 千伏线路：征地、塔基、架线、验收"),
        ("土建安装", "场地、基础、吊装、电缆敷设，工期 270 天"),
        ("并网试验", "调试、试运行、质保期服务，都在 EPC 里"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "价格分层",
        "一瓦时从电芯走到并网（元/瓦时）",
        source="来源：北极星储能网、储能与电力市场（2026-12-22）。",
        punch="每往上一层，加的是设备、施工和并网。",
        foot="说明：时长与边界口径不同，仅作量级对照，不可直接相减。")

    hbars(ax, [
        ("电芯", 0.34, NAVY),
        ("直流系统", 0.42, TEAL),
        ("2 小时系统", 0.59, RED),
        ("4 小时 EPC", 0.83, SLATE),
    ], x_right=0.850, y_top=0.740, step=0.076, bar_h=0.058,
        scale=0.95, value_fmt="{:.2f}", label_size=8.2, value_size=8.6)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.417, "竞争最狠的两层", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    rows = [
        ("直流系统", "中车株洲所 0.4239 对宁德时代 0.445，差约 5%"),
        ("2 小时系统", "中车株洲所 0.5909 对宁德时代 0.5911，几乎持平"),
        ("EPC", "三家 0.830、0.832、0.834，极差 0.004 元"),
    ]
    y = 0.372
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.6, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.036

    save(fig, "图2_电价分层")


def fig3():
    fig, ax = page(
        "三层账",
        "谁有溢价，谁在贴成本",
        source="来源：北极星储能网、储能与电力市场（2026-12-22）。",
        punch="电芯卷到无利，构网型还有三成溢价。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("电芯与直流", NAVY, "薄利",
         "电芯约 0.34 元/\n瓦时；直流系统集\n采中车 0.4239、\n宁德 0.445 元/瓦\n时，差约 5%；头\n部厂往下做系统、\n做 EPC，只因单卖\n电芯利润太薄。",
         "贴成本", "卷的是规模与\n良率。"),
        ("系统与 EPC", RED, "极窄价差",
         "2 小时系统 0.5909\n对 0.5911 元/瓦\n时；4 小时 EPC\n三家 0.830、\n0.832、0.834，极\n差 0.004 元；土\n建、升压站、送出\n线路不随电芯降价。",
         "算到骨头", "再低就要亏。"),
        ("构网与长时", TEAL, "还有溢价",
         "构网型 4 小时 EPC\n1.13—1.18 元/瓦\n时，比跟网型贵约\n三成，买的是惯量\n与电压支撑；全钒\n液流光电解液就\n0.97—1.03 元/瓦时。",
         "门槛", "技术换溢价。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
