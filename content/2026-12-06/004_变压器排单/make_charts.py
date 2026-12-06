# -*- coding: utf-8 -*-
"""《变压器订单排到 2027 年，美国人要等三年》配套图表

事实口径：
  · 美国本土大型变压器交期最长 3 年以上，欧洲普遍超 2 年。
  · 中国常规订单 10 个月内、急单 6 个月（行业公开口径）。
  · 2026 年前十个月出口 642 亿元同比 +23%；2025 全年 646 亿元、均价 20.5 万元。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "三十个月的时间差",
        "大型电力变压器交付周期（月）",
        source="来源：美国能源部及行业公开信息；中国电力企业联合会 2026-12。",
        punch="美国等三年，中国等十个月。",
        foot="说明：为各国典型项目口径，不同电压等级差异较大。")

    hbars(ax, [
        ("美国本土", 36, RED),
        ("欧洲本土", 24, SLATE),
        ("中国常规订单", 10, NAVY),
        ("中国急单", 6, TEAL),
    ], x_right=0.780, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{} 个月", label_size=8.4, value_size=9.4, scale=36)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "出口的三个数字", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("642 亿元", "2026 年前十个月出口，同比 +23%。"),
        ("646 亿元", "2025 年全年出口，同比 +36%。"),
        ("20.5 万元", "2025 年出口单台均价，涨约三分之一。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=8.0, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_等三年和等十月")


def fig2():
    fig, ax = page(
        "三个需求撞在同一年",
        "老旧电网、新能源并网、AI 算力",
        source="来源：IEA《2026 年世界能源投资报告》；美国能源部公开信息。",
        punch="一个超大规模数据中心的负荷，等于一座中型城市。",
        foot="说明：1 吉瓦为单站点用电负荷，非全年用电量。")

    flow(ax, [
        ("老旧电网", "设备超期\n三成输电老化", GRAY),
        ("新能源并网", "分散建站\n每片都要升压", RED),
        ("AI 数据中心", "单站 1GW\n相当于一座城", NAVY),
        ("交期拉长", "美国三年\n欧洲两年", TEAL),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "三个规模数字", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("1.6 万亿美元", "2026 年全球电力供应与基础设施投资。"),
        ("2 万亿美元", "计入终端电气化支出后的口径。"),
        ("1 吉瓦", "单个超大规模 AI 数据中心用电负荷。"),
        ("30 年", "变压器正常使用寿命，欧美多在超期服役。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=8.0, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.230, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_三个需求")


def fig3():
    fig, ax = page(
        "快，是一种壁垒",
        "中国变压器的三张牌",
        source="来源：中国电力企业联合会 2026-12；企业公开信息。",
        punch="制造业最硬的壁垒，是多久能交。",
        foot="说明：三张牌为公开信息归纳，不代表全部竞争力。")

    columns(ax, [
        ("第一张", NAVY, "链条是齐的",
         "· 铜材、硅钢有配套\n"
         "· 材料加工在周边\n"
         "· 改设计跟得快\n"
         "· 垂直整合集群\n"
         "· 产能占全球六成",
         "效果", "缺件不停线\n改型不用等\n交货能算准"),
        ("第二张", RED, "交付方式变了",
         "· 从卖设备到卖方案\n"
         "· 预制舱国内总装\n"
         "· 现场只做拼装\n"
         "· 工期两年压到半年\n"
         "· 客户复购更高",
         "效果", "把工地的时间\n搬回工厂\n省的是总工期"),
        ("第三张", TEAL, "高端跟上了",
         "· ±500 千伏柔直\n"
         "· 自主铁心结构\n"
         "· 套管插拔式安装\n"
         "· 绕组光纤测温\n"
         "· 从进口变出口",
         "效果", "不再只卖\n中低端配电\n单价涨三分之一"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三张牌")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
