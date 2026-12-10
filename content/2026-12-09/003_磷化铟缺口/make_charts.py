# -*- coding: utf-8 -*-
"""《磷化铟缺口超过 70%，光纤价格涨了五倍》配套图表

事实口径：
  · Yole：2026 磷化铟缺口超 70%；2025 年 80%+ 需求来自 AI 数据中心。
  · 2026 年 EML+CW-DFB 月产能约 5070 万颗；光纤缺口 1.8 亿芯公里。
  · EML 三强占七成以上，欧美日九成以上产能。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "缺口 70%，产能排到 2029 年",
        "光通信上游的四个关键数",
        source="来源：Yole；TrendForce；Lumentum 公开表述。",
        punch="一颗芯片占掉高端光模块一半以上的物料成本。",
        foot="说明：缺口为机构测算值，随 AI 资本开支节奏变化。")

    kpi_row(ax, [
        ("磷化铟缺口", "超 70%", "2026 年预计", RED),
        ("AI 激光器产能", "排至 2029", "新建需三到五年", NAVY),
        ("月产能", "5070 万颗", "EML 与 CW-DFB", TEAL),
        ("光纤缺口", "1.8 亿", "芯公里", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么偏偏是磷化铟", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("硅不发光", "硅是间接带隙，电子跃迁的能量变成热，做不了激光器。"),
        ("磷化铟发光", "直接带隙，波长落在光纤损耗最低的 1310 与 1550 纳米。"),
        ("晶体难长", "液封直拉或垂直梯度凝固，温度与配比都难控。"),
        ("扩产太慢", "衬底扩产 18—36 个月，追不上 AI 的节奏。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.176, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图1_缺口有多大")


def fig2():
    fig, ax = page(
        "三个环节，三种紧张",
        "衬底、芯片与光纤",
        source="来源：TrendForce；Yole；行业数据汇总 2026-12。",
        punch="越上游、扩产越慢的环节，涨幅越大。",
        foot="说明：价格为特定规格口径，不同区域与订单量差异较大。")

    columns(ax, [
        ("上游", RED, "磷化铟衬底",
         "· 扩产周期 18—36 个月\n"
         "· 晶体生长难控缺陷\n"
         "· 精铟自 2024 初涨 180%\n"
         "· 海外锁长单\n"
         "· 交期持续拉长",
         "卡点", "材料与工艺\n不是砸钱\n就能扩出来"),
        ("中游", NAVY, "光芯片 EML",
         "· 三强占七成以上\n"
         "· 欧美日九成以上产能\n"
         "· 占高端模块 BOM 过半\n"
         "· 英伟达各投 20 亿美元\n"
         "· 产能排到 2029 年",
         "卡点", "外延质量\n与长期可靠性\n认证极慢"),
        ("配套", TEAL, "光纤与设备",
         "· 全球缺口 1.8 亿芯公里\n"
         "· 现货涨 2.8—5 倍\n"
         "· G.657.A2 涨 650%\n"
         "· 光网络设备涨约 50%\n"
         "· 交期 3 个月变 12—15 个月",
         "卡点", "预制棒产能\n被高端挤占\n普通光纤也涨"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_三类材料")


def fig3():
    fig, ax = page(
        "卡在发光这一环",
        "从衬底到光模块的四步",
        source="来源：行业公开资料汇总，2026-12。",
        punch="预付款涨 1068%，说明下游认定「拿不到货比贵更可怕」。",
        foot="说明：工序划分为通用路径，不同技术方案顺序略有差异。")

    flow(ax, [
        ("衬底", "磷化铟晶圆\n18—36 个月", RED),
        ("外延", "长几层薄膜\n决定良率", NAVY),
        ("光芯片", "EML 或 CW\n三强占七成", SLATE),
        ("光模块", "800G / 1.6T\n芯片占一半成本", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "国产的突破口在换道", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("老路线", "EML 直接调制，一颗芯片兼顾发光与调制，技术最难。"),
        ("新路线", "硅光加外置光源，CW 激光器只管发光，门槛低一档。"),
        ("国产位置", "源杰 1.6T CW 已百万级出货，200G EML 通过认证。"),
        ("差距在哪", "拿到的是量的份额，不是利润的份额。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.160, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_产业链卡点")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
