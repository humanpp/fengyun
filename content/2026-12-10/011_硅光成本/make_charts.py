# -*- coding: utf-8 -*-
"""《同样的光模块，激光器成本从 160 美元掉到 15》配套图表

事实口径：
  · 1.6T 激光器成本：EML 约 160 美元，硅光 15—20 美元（8 颗变 4 颗）。
  · 1.6T 硅光渗透率 70%—80%；CPO 2026 年约 0.5%。
  · 三家龙头前三季归母净利 357 亿元，经营现金流 109 亿元。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, vbars)


def fig1():
    fig, ax = page(
        "两个价",
        "1.6T 光模块里激光器的成本（美元）",
        source="来源：中信建投 2026-11；淞基新一代信息技术网 2026。",
        punch="不是硅光的激光器更好，是它用得更少。",
        foot="说明：为 BOM 口径的产业测算，非采购发票价。")

    kpi_row(ax, [
        ("EML 方案", "160 美元", "每个 1.6T 模块 8 颗", RED),
        ("硅光方案", "15—20 美元", "同样的带宽，只用 4 颗", NAVY),
        ("1.6T 硅光渗透率", "70%—80%", "800G 时代为 50%—60%", TEAL),
        ("1.6T 供需缺口", "约 40%", "需求 2500 万只对产能 1500 万", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "八倍差，其实是两层差乘起来", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("单价差", "硅光用的连续光激光器结构更简单，单价更低。"),
        ("用量差", "4 颗对 8 颗，直接少一半；两层乘起来才是八倍。"),
        ("代价", "调制挪到硅波导上，难题从「做激光器」换成「做封装」。"),
        ("一句话", "它不是全面更好，是把难点换了个位置。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_两个价")


def fig2():
    fig, ax = page(
        "三条路线",
        "2026 年光模块的三种做法",
        source="来源：中信建投 2026-11；集邦咨询；腾讯新闻 2026-12-08。",
        punch="一项新架构能不能上，不看性能多好，看坏了怎么修。",
        foot="说明：渗透率为机构预测值，2026 年尚未结束。")

    columns(ax, [
        ("传统路线", SLATE, "EML",
         "激光与调制同一颗芯片\n每个模块装 8 颗\n成本约 160 美元\n受磷化铟衬底限制\n订单排到 2027 年底",
         "最难在衬底", "扩产投资大\n周期长"),
        ("当下主流", RED, "硅光",
         "只装 4 颗激光器\n成本 15—20 美元\n1.6T 渗透 70%—80%\n2026 年过半销售额\n晶圆产能已售罄",
         "最难在封装", "压力从激光器\n搬到晶圆"),
        ("下一轮", TEAL, "CPO",
         "光引擎封装在芯片旁\n不再用可插拔模块\n2026 年渗透约 0.5%\n2030 年预计 35%\n国内 NPO 已试点",
         "最难在运维", "坏了要换板\n不是换模块"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_三条路线")


def fig3():
    fig, ax = page(
        "利润与现金",
        "三家龙头前三季度的两个数（亿元）",
        source="来源：三家公司定期报告，经腾讯新闻 2026-12-08 汇总。",
        punch="利润 357 亿，现金 109 亿，差的钱压在仓库和账上。",
        foot="说明：经营现金流为经营活动产生的现金流量净额。")

    vbars(ax, [
        ("归母净利润", 357, NAVY),
        ("经营现金流", 109, RED),
    ], x0=0.160, base_y=0.385, max_h=0.275, width=0.140, gap=0.120,
        scale=357.0, label_size=9.0, value_size=13.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "差额变成了什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "其中一家期末存货 238.78 亿元、较年初增加 112 亿元；应收账款从 62.77 亿元增至 173.09 亿元；预付款 15.67 亿元。缺货周期里是安全垫，需求转弱时是风险敞口。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_利润与现金")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
