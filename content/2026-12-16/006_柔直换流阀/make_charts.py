# -*- coding: utf-8 -*-
"""《一条柔直线路，换流阀从配角变成最贵的设备》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "换流阀变主角",
        "常直最贵是换流变，柔直最贵是换流阀",
        source="来源：民生证券；南方经济 2026；同花顺 2026。",
        punch="换流阀从配角变成了主角。",
        foot="说明：占比为设备投资结构口径，随具体工程差异较大。")

    kpi_row(ax, [
        ("常直换流阀占比", "约 27%", "换流变约 54%", NAVY),
        ("柔直换流阀占比", "约 57%", "换流变降至 29%", RED),
        ("柔直阀单 GW", "4.73 亿元", "常直仅 0.49 亿元", SLATE),
        ("甘浙工程", "43.46 亿元", "哈重工程的 3.5 倍", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么差这么多", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("常直", "半控型晶闸管，只能控制开通，关断依赖电网电压。"),
        ("柔直", "全控型 IGBT，开通关断都可控。"),
        ("结果", "器件从半控变全控，单价贵几倍，配套也复杂。"),
        ("含义", "不是加了点东西，是换了一整套器件体系。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_换流阀变主角")


def fig2():
    fig, ax = page(
        "为什么柔直非用不可",
        "半控有个死穴：换相失败",
        source="来源：行业公开资料 2026。",
        punch="柔直能做常直做不到的事。",
        foot="说明：场景为典型应用，不代表全部工程。")

    columns(ax, [
        ("常直", GRAY, "换相失败",
         "半控晶闸管\n靠电网电压\n关断。\n\n受端电网一弱、\n电压一波动，\n就关不断。\n\n功率瞬间\n掉下去甚至停运。",
         "限制", "只能送电\n到强电网。"),
        ("柔直", RED, "可自换相",
         "全控 IGBT，\n不需要依赖\n电网电压。\n\n无换相失败，\n可自换相。\n\n有功无功\n可独立调节。",
         "能力", "弱电网、\n无源网络、\n背靠背。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.440)

    save(fig, "图2_为什么柔直")


def fig3():
    fig, ax = page(
        "器件路线",
        "换一种器件，砍掉一半成本",
        source="来源：同花顺 2026；行业技术鉴定公开信息。",
        punch="成本的大头，在器件选型那一步就定了。",
        foot="说明：单 GW 价值量为工程中标口径，不同项目差异大。")

    vbars(ax, [
        ("大湾区柔直阀\n（亿元/GW）", 4.73, NAVY),
        ("棠下 IGCT 方案\n（亿元/GW）", 2.34, RED),
    ], x0=0.180, base_y=0.385, max_h=0.275, width=0.150, gap=0.160,
        scale=6.0, label_size=8.2, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "6.5kV/4kA IGCT 方案可比 4.5kV 方案降损耗约 23%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "IGBT 占换流阀价值 40%—50%，90% 以上依赖进口；直流支撑电容占 25%—30%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_器件路线")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
