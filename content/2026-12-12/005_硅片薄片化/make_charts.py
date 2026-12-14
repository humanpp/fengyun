# -*- coding: utf-8 -*-
"""《硅片薄到 130 微米，省下的硅料不够赔碎片》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns)


def fig1():
    fig, ax = page(
        "薄了多少，硬了多少",
        "160 微米 到 130 微米，四个数一起变",
        source="来源：微信公号《薄到 130 微米以下，隐裂从哪里来》专题分析 2026。",
        punch="刚度按厚度的三次方掉，省下的硅跟赔掉的碎片从这里开始对冲。",
        foot="说明：以 182 毫米方形硅片、24% 转换效率计。")

    kpi_row(ax, [
        ("每片重量", "12.3 → 10.0", "克 / 片", NAVY),
        ("每瓦硅耗", "-19%", "1.55 → 1.26 克", TEAL),
        ("弯曲刚度", "只剩 54%", "按厚度三次方掉", RED),
        ("表面弯曲应力", "+51%", "与厚度平方成反比", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "薄片化为什么一直是主战场", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("尺寸走完了", "182 与 210 合计占新增需求九成以上，210 市占 48.1% 首超 182。"),
        ("拉晶放缓", "非硅成本四年降约 27%，2026 年降本速度收到年均约 4%。"),
        ("剩下的空间", "在厚度上，一微米一微米地抠。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.200, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.046

    save(fig, "图1_薄多少与硬多少")


def fig2():
    fig, ax = page(
        "碎片率翻倍，是量级变化",
        "同一道工序，160 微米 与 130 微米以下（未优化）",
        source="来源：微信公号专题分析 2026，为工程试验与公开数据量级归纳。",
        punch="破片看得见，隐裂看不见——它等到电站上才裂开。",
        foot="说明：具体产线随设备、线材、料型与工艺窗口而异，不可直接套用。")

    columns(ax, [
        ("160 微米", SLATE, "基准",
         "电池端传输印刷\n0.1%—0.3%\n\n串焊破片\n0.05%—0.2%\n\n串焊新增隐裂\n0.2%—0.5%\n\n层压新增隐裂\n0.1%—0.3%",
         "运输安装后", "新增隐裂\n0.1%—0.5%"),
        ("130 微米以下 · 未优化", RED, "1.5—3 倍",
         "电池端传输印刷\n0.3%—0.8%\n\n串焊破片\n0.15%—0.6%\n\n串焊新增隐裂\n0.6%—1.5%\n\n层压新增隐裂\n0.3%—1.0%",
         "运输安装后", "新增隐裂\n0.3%—1.5%"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.440)

    save(fig, "图2_碎片率翻倍")


def fig3():
    fig, ax = page(
        "良率差 2.6 个点，等于 4200 万",
        "2026 年硅片良率的分层",
        source="来源：中项网 2026。",
        punch="差的不是一台设备，是三个子系统没调到同一个窗口。",
        foot="说明：热场控制、线网张力、冷却流场三大子系统协同失配，单一设备升级无效。")

    kpi_row(ax, [
        ("头部三家", "≥98.5%", "硅片良率", TEAL),
        ("二线企业", "≤97.2%", "硅片良率", SLATE),
        ("单吉瓦年成本差", "4200 万", "良率差 2.6 个点的价", RED),
    ], x0=0.050, y=0.640, w_each=0.285, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.290, LIGHT, face=PALE)
    ax.text(0.068, 0.562, "还有一个反作用力：翘曲", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.544, 0.544], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("曲率", "与厚度平方成反比，130 微米相对 160 微米放大约 1.5 倍。"),
        ("标准", "电池片金属化后，弓高允许值收紧到 1 毫米以内。"),
        ("数据", "210 毫米硅片在 120 微米厚度下，翘曲超标率升到 18%。"),
        ("后果", "不是破，是抓不住——下游碎片率跳升。"),
    ]
    y = 0.512
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.046

    save(fig, "图3_三个数")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
