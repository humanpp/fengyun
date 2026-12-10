# -*- coding: utf-8 -*-
"""《组件排产降了 4.4%，BC 产线反而不降》配套图表

事实口径：
  · 12 月组件排产 37—38GW，环比约 -4.4%，为 7 月以来首次明显下调。
  · 常规 TOPCon 因能效要求临近减产技改；BC 排产不降反升。
  · 组件成交 0.66—0.73 元/W；集中式回暖、高效分布式回调。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "高位撑了五个月，终于降了",
        "12 月组件排产与价格的四个关键数",
        source="来源：SMM，经华福证券 2026-12-06 引述；Mysteel 2026-12-04。",
        punch="降的不是需求，是产线要改。",
        foot="说明：排产为计划量，实际产出受订单与检修影响可能调整。")

    kpi_row(ax, [
        ("12 月排产", "37—38GW", "环比约 -4.4%", RED),
        ("TOPCon 报价", "0.69—0.72", "元/W，头部", NAVY),
        ("二线报价", "0.66—0.68", "元/W", TEAL),
        ("成交区间", "0.66—0.73", "元/W", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "三个原因一起压", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("需求", "集中式抢装进入收尾，新增招标规模大幅萎缩。"),
        ("库存", "整体水位仍高，去化靠清理低效组件而非需求拉动。"),
        ("价格", "成交重心小幅下移，二线低价出货。"),
        ("但幅度不大", "4.4% 是「控节奏」，不是「踩刹车」。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图1_排产下降")


def fig2():
    fig, ax = page(
        "两条路线，两个方向",
        "常规 TOPCon 与 BC 的处境",
        source="来源：SMM 与华福证券 2026-12-06；行业公开资料。",
        punch="一个要改产线，一个不用改。",
        foot="说明：效率与成本对比随技术迭代快速变化，此处为当前时点口径。")

    columns(ax, [
        ("常规 TOPCon", RED, "减产技改",
         "· 能效要求临近\n"
         "· 栅线要更细更密\n"
         "· 钝化层要升级\n"
         "· 掺杂工艺要调整\n"
         "· 停线调试数周到数月",
         "结果", "排产下降\n良率要重新爬\n短期出货受影响"),
        ("BC 路线", TEAL, "订单充足",
         "· 栅线与电极在背面\n"
         "· 正面无遮光\n"
         "· 工艺更复杂成本更高\n"
         "· 效率也更高\n"
         "· 分布式愿付溢价",
         "结果", "排产不降反升\n但份额仍小\n看长期良率"),
    ], y=0.300, h=0.420, x0=0.045, gap=0.030, w=0.440)

    save(fig, "图2_两条路线")


def fig3():
    fig, ax = page(
        "分化是怎么来的",
        "从产线改造到价格分层",
        source="来源：行业公开资料汇总，2026-12。",
        punch="统一价格的市场只能打价格战；分层之后才有溢价。",
        foot="说明：为一般性机制归纳，不针对特定企业。")

    flow(ax, [
        ("能效要求", "部分产线\n要达标", GRAY),
        ("产线技改", "停线调试\n良率重爬", RED),
        ("常规减产", "排产下降\n4.4%", NAVY),
        ("高效挺价", "高功率与 BC\n价格持稳或上移", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "三种价格，三个市场", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("常规 TOPCon", "涨跌并存，报价区间拉宽，成交重心下移。"),
        ("高功率 TOPCon", "供给相对少，部分项目有硬要求，价格小幅上移。"),
        ("BC 组件", "整体持稳，供需在相对平衡的位置。"),
        ("所以", "价格不再是一个市场价，而是几个市场价。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_分化怎么来的")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
