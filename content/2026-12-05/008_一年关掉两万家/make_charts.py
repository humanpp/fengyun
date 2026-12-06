# -*- coding: utf-8 -*-
"""《一年关掉两万多家药店，为什么还没关完》配套图表

事实口径（中康等行业机构经媒体整理；新浪财经/诊锁界 2026-12-04）：
  · 2024 年 68.37 万家 → 2025 年 65.64 万家，净减约 2.72 万家。
  · 连锁门店减量占 76.6%；闭店率 1.5%（2022）→ 7.9%（2025）。
  · 合理区间测算 56—61 万家。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "从 68 万到 65 万",
        "全国零售药店数量转折（万家）",
        source="来源：中康等行业机构，经媒体整理；新浪财经（诊锁界）2026-12-04。",
        punch="关的是边角店，开的是社区店。",
        foot="说明：各机构统计口径不同（含加盟、含非药品门店），数据存在差异。")

    hbars(ax, [
        ("2024 年峰值", 68.37, SLATE),
        ("2025 年", 65.64, NAVY),
        ("测算合理上限", 61.00, TEAL),
        ("测算合理下限", 56.00, RED),
    ], x_right=0.800, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{:.2f}", label_size=8.6, value_size=10.0, scale=68.37)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.427, "一年净减 2.72 万家，七成六是连锁关的",
            fontsize=8.6, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.409, 0.409], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.371, "闭店率从 2022 年的 1.5% 升到 2025 年的 7.9%，五年翻五倍。",
            fontsize=7.7, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.323, "还要再关四五万家，才到平衡点。",
            fontsize=7.9, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_三个数")


def fig2():
    fig, ax = page(
        "钱为什么赚不到了",
        "四个原因，一个比一个硬",
        source="来源：行业媒体整理 2026-12；国家医保局、药监部门公开要求。",
        punch="一个小区三千人、三家药店，谁都不饱。",
        foot="说明：四条为归纳，非统计分类。")

    flow(ax, [
        ("密度过高", "几步一家\n客流被分流", SLATE),
        ("集采压价", "卖药差价\n被压薄", RED),
        ("合规抬门槛", "飞检、在岗\n溯源、温湿度", NAVY),
        ("主动退出", "放弃医保资质\n或直接闭店", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "还有一条被寄予厚望、但没兑现的", fontsize=8.6,
            color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("处方外流", "过去以为医院处方会流到药店，院边店因此吃香。"),
        ("现实", "外流不及预期，单纯靠医院流量的门店难度加大。"),
        ("线上分流", "即时配送平台把常见病、慢病用药需求分走。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.166, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_为什么赚不到钱")


def fig3():
    fig, ax = page(
        "谁在关，谁在开",
        "总量下降不等于行业萎缩",
        source="来源：行业媒体整理 2026-12；机构测算，非政策目标。",
        punch="每一家关门，都在给隔壁店送客流。",
        foot="说明：分类为定性归纳，未做门店数拆分。")

    columns(ax, [
        ("在关的", RED, "四类门店",
         "· 位置差的边角店\n"
         "· 只靠价格战的小店\n"
         "· 合规风险高的中小连锁\n"
         "· 纯靠医保刷量的店",
         "结果", "单店产出低\n成本却刚性"),
        ("在开的", TEAL, "社区与慢病",
         "· 深耕社区的门店\n"
         "· 做慢病管理\n"
         "· 会员健康服务\n"
         "· 县域优质点位",
         "结果", "客流向优质店\n集中"),
        ("在变的", NAVY, "门店功能",
         "· 从卖药到健康服务\n"
         "· 血压血糖检测\n"
         "· 用药重整、随访\n"
         "· 对店员要求提高",
         "结果", "数量在减\n功能在增"),
    ], y=0.355, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_谁在关谁在开")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
