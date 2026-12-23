# -*- coding: utf-8 -*-
"""《12 英寸硅片涨了 15%，国产化率还卡在两成》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars, hbars)


def fig1():
    fig, ax = page(
        "AI 在吃硅片",
        "每颗芯片更费材料",
        source="来源：SEMI、SUMCO 预测 2026。",
        punch="不是买的人多了，是每个产品更费材料了。",
        foot="说明：需求为月度片数口径，含先进制程与存储。")

    kpi_row(ax, [
        ("全球 12 英寸需求", "1,000 万片/月", "SEMI 预测 2026", NAVY),
        ("AI 相关需求", "100 万片/月", "SUMCO 预测", RED),
        ("占比", "10% 以上", "占全球总需求", SLATE),
        ("两轮累计涨幅", "超过 15%", "高端 18%—22%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么 AI 这么耗硅片", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("面积", "AI 芯片面积可能是普通芯片的几倍，一片切出的颗数少。"),
        ("层数", "先进制程多重曝光，工序长、报废率高。"),
        ("存储", "HBM 堆叠同样在消耗硅片。"),
        ("含义", "需求增长最硬的一种形式：单耗上升。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_AI吃硅片")


def fig2():
    fig, ax = page(
        "两轮涨价，高端更狠",
        "同一个行业，涨出了三倍差",
        source="来源：信越、SUMCO、环球晶圆涨价函 2026-05；行业报道。",
        punch="硅片不是一个统一的市场，它已经分层了。",
        foot="说明：涨幅为报价函口径，实际成交随长协与客户结构不同。")

    hbars(ax, [
        ("12 英寸常规硅片（涨幅%）", 6.5, NAVY),
        ("国内全系列（涨幅%）", 12.5, SLATE),
        ("高端专用 AI/HPC（涨幅%）", 20.0, RED),
    ], x_right=0.760, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}%", label_size=8.2, value_size=9.2, scale=24.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.418, "常规涨 5%—8%，高端涨 18%—22%", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "国内厂商同步跟进：自 7 月 1 日起全系列上调 10%—15%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "能高端的有定价权，只能做中低端的跟着涨但没议价权。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_两轮涨价")


def fig3():
    fig, ax = page(
        "追赶期的拧巴",
        "需求涨、价格涨、利润降",
        source="来源：集微咨询、各公司公告 2026。",
        punch="国产化率是一个平均数，它掩盖了分层。",
        foot="说明：国产化率按中国大陆 12 英寸硅片出货口径。")

    columns(ax, [
        ("国产化", RED, "15%—20%",
         "2025 年\n中国大陆\n12 英寸国产化率。\n\n2026 年预计\n25%—30%。\n\n全球前五约占八成。",
         "结构", "中低端推进快，\n先进正片仍缺。"),
        ("利润", NAVY, "4.9%",
         "国内厂商\n毛利率。\n\n2022 年是\n28.3%。\n\n扩产太快 +\n结构偏低端。",
         "原因", "用利润\n换份额。"),
        ("产能", TEAL, "700 万片/月",
         "行业整体\n规划产能。\n\n一条线 18—24 个月\n才能爬坡。\n\n2028 年或过剩。",
         "风险", "中低端先过剩，\n高端仍紧缺。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_扩产与技术")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
