# -*- coding: utf-8 -*-
"""《卡住 AI 芯片的不是光刻机，是交期 8 个月的设备》配套图表

事实口径：
  · CoWoS 月产能 2026 年底 13—14 万片、2027 年底约 20 万片，客户需求约 18 万片/月。
  · 2026 年缺口约 20%，交期 52—78 周，关键设备交期约 8 个月。
  · 先进封装资本开支：高端不足 30%，中端超 70%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, flow)


def fig1():
    fig, ax = page(
        "缺口与交期",
        "2026 年底 CoWoS 的四个数",
        source="来源：SemiLynk 产业调研，经电子工程专辑 2026-12-01；闪德资讯 2026-12。",
        punch="四年十倍，还是不够。",
        foot="说明：产能与需求为机构测算口径，非台积电公告。")

    kpi_row(ax, [
        ("2026 年底月产能", "13—14 万片", "2022 年约 1.2 万片", NAVY),
        ("客户月均需求", "18 万片", "2027 年口径", SLATE),
        ("供需缺口", "约 20%", "2027 年仍难合上", RED),
        ("订单交期", "52—78 周", "今天下单，明年才轮到", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么扩不出来", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("设备", "关键设备交期约 8 个月，今天下单，明年下半年才变成产能。"),
        ("资金", "先进封装资本开支七成流向中端，高端段不足三成。"),
        ("面积", "新一代加速器的硅中介层面积在扩大，抵消一部分净增产能。"),
        ("分配", "英伟达一家锁定台积电 2026 年一半以上产能。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_缺口与交期")


def fig2():
    fig, ax = page(
        "三种涨价，不是一回事",
        "2026 年封装环节的三种定价机制",
        source="来源：SemiLynk 产业调研 2026-12；三家公司 2026 年三季报；行业研报汇总。",
        punch="一边在卖时间，一边在卖成本。",
        foot="说明：毛利率为季报口径，与产业调研口径的增值率不可混用。")

    columns(ax, [
        ("稀缺溢价", RED, "CoWoS",
         "排期延到 2027 年\n客户接受 10%—20% 涨幅\nAI 封装毛利率 48%—55%\n不需 EUV，增值率约 50%",
         "挣的是稀缺的钱", "排期越长\n价越站得住\n交期一松就回头"),
        ("成本传导", NAVY, "国内封测",
         "产能利用率 88%\n铜与塑封料在涨\n单季毛利率 17.48%\n前三季累计 16.01%",
         "挣的是效率的钱", "材料涨了\n才跟着报\n毛利率不一定抬"),
        ("材料顶价", TEAL, "显示驱动封测",
         "台厂年内涨三次\n累计 20%—25%\n被面板周期推着\n不是产能不够",
         "挣的是周期的钱", "面板一冷\n价就没了\n性质是成本传导"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_三种定价")


def fig3():
    fig, ax = page(
        "八个月的距离",
        "一笔扩产投资要走的四步",
        source="来源：SEMI、SemiLynk 产业调研，2026-12。",
        punch="想扩产的人不缺钱，缺的是时间。",
        foot="说明：交期为行业通行口径，不同设备差异较大。")

    flow(ax, [
        ("设备下单", "关键设备\n交期约 8 个月", RED),
        ("设备到位", "明年下半年\n才转成产能", NAVY),
        ("良率爬坡", "客户重新\n认证与验证", SLATE),
        ("排期交付", "2027 年的\n排期才轮到", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "三个数决定这一段的松紧", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("设备交期", "在 8 个月上下，涨价是稀缺性的；回落到 4 个月，地基就松了。"),
        ("排期长度", "客户排到 2027 年，说明产能真紧；排期一缩短，就是宽松的领先信号。"),
        ("资本流向", "七成投中端、三成投高端，缺口就很难被真正补上。"),
        ("一句话", "这一段的价不是成本加出来的，是排队排出来的。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_八个月的距离")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
