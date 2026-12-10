# -*- coding: utf-8 -*-
"""《减产一年，多晶硅库存还有 40 万吨没卖完》配套图表

事实口径：
  · 库存超 40 万吨；11 月产量 8.6 万吨、12 月 8.4 万吨，折算可用约 4.8 个月。
  · 头部报价 42—43 元/千克，致密料均价 36 元，期货 33 元。
  · 组件 11 月排产约 37GW，12 月再降 1—2GW；电池片 11 月 48GW，环比 -4%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "减产的链条，每一环都在减",
        "从硅料库存到组件排产",
        source="来源：Mysteel 光伏周报 2026-12-04；索比光伏网 2026-12。",
        punch="40 万吨库存，够下游用将近五个月。",
        foot="说明：产量为月度口径，排产为组件与电池片环节的月度计划量。")

    flow(ax, [
        ("库存 40 万吨", "折算可用\n约 4.8 个月", RED),
        ("硅片按需采购", "消化库存\n不备隔夜料", NAVY),
        ("电池片 48GW", "11 月排产\n环比 -4%", SLATE),
        ("组件 37GW", "12 月再降\n1—2GW", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "四组数字，一个方向", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("产量在减", "11 月 8.6 万吨，12 月 8.4 万吨，降幅已经很有限。"),
        ("库存在压", "40 万吨对应货值约 144 亿元，还要付利息与仓储。"),
        ("需求在退", "组件 12 月再降 1—2GW，集中式抢装已到收尾。"),
        ("价格在让", "致密料均价一周跌 9.32%，明稳暗降在扩散。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.172, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_链条怎么传")


def fig2():
    fig, ax = page(
        "同一天，三个价格",
        "多晶硅价格（元/千克）",
        source="来源：常州市光伏行业协会 2026-12；Mysteel 2026-12-04。",
        punch="报 42 元、卖 36 元、期货 33 元，中间隔着近三成。",
        foot="说明：报价为头部企业复投料口径，均价为 N 型致密料市场成交口径。")

    hbars(ax, [
        ("头部复投料报价", 42.5, NAVY),
        ("致密料成交均价", 36.0, TEAL),
        ("期货价格", 33.0, RED),
    ], x_right=0.800, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}", label_size=9.0, value_size=11.0, scale=42.5)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "三个价格说明三件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("报价守锚", "头部报 42—43 元，是为了守住价格参照，成交靠暗降。"),
        ("均价失真", "36 元是成交口径，返利、账期、运费都在这个数字外。"),
        ("期货先走", "33 元定的是三个月后，市场已提前把结果定完。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.172, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_三个价格")


def fig3():
    fig, ax = page(
        "出清的三步，现在走到第二步",
        "三种退出方式，各有各的代价",
        source="来源：行业公开资料汇总，2026-12。",
        punch="产能能限，库存限不住，真正的出清必须有人退出。",
        foot="说明：颗粒硅与改良西门子法电耗差异为行业通行口径。")

    columns(ax, [
        ("第一步", RED, "二三线亏现金",
         "· 成本高、规模小\n"
         "· 拿不到低价电\n"
         "· 先降负荷再检修\n"
         "· 停线有重启成本\n"
         "· 不愿彻底停",
         "结果", "产能没退\n只是产量\n暂时消失"),
        ("第二步", NAVY, "头部一体化扛",
         "· 硅料亏、硅片赚\n"
         "· 环节间转移利润\n"
         "· 敢报 42 元守锚\n"
         "· 靠整体现金流撑\n"
         "· 拖得起",
         "结果", "价格被托住\n出清被拉长\n时间换空间"),
        ("第三步", TEAL, "产能被改造",
         "· 停线被同行买走\n"
         "· 改成颗粒硅\n"
         "· 或转电子级\n"
         "· 流化床电耗更低\n"
         "· 但杂质控制难",
         "结果", "降本手段\n不是完全替代\n要掺着用"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三种出清方式")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
