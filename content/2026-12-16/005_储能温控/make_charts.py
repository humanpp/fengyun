# -*- coding: utf-8 -*-
"""《储能温控：液冷一套 2400 万一个吉瓦，是风冷的两倍》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "量价齐升",
        "单 GW 价值量翻一倍多",
        source="来源：博研咨询 2026；三个皮匠报告 2026。",
        punch="增速高于装机增速，靠的是结构升级。",
        foot="说明：单 GW 价值量为系统温控设备口径，液冷含冷板与主机。")

    kpi_row(ax, [
        ("风冷价值量", "1,150 万元/GW", "1,000—1,300 万元区间", GRAY),
        ("液冷价值量", "2,400 万元/GW", "2,200—2,600 万元区间", RED),
        ("中国市场规模", "245—265 亿元", "同比增速 42%+", NAVY),
        ("大储渗透率", "75%+", "电网侧接近 95%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "液冷一套贵在哪", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("部件", "冷板、管路、冷却液、水冷主机、换热、控制。"),
        ("占比", "液冷机组约占整套温控成本 45%。"),
        ("细分", "冷板式占液冷路线 70% 以上，是 1GWh 以上大储标配。"),
        ("背景", "2025 年中国市场约 180 亿元，2026 年跨越式扩容。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_量价齐升")


def fig2():
    fig, ax = page(
        "温差决定寿命",
        "液冷换热能力是风冷 6 倍",
        source="来源：三个皮匠报告 2026；博研咨询。",
        punch="它省的不是电费，是电池寿命。",
        foot="说明：IRR 为浙江地区 2000kWh 两充两放测算，含运行收益。")

    vbars(ax, [
        ("风冷温差\n（℃以上）", 7.0, GRAY),
        ("液冷温差\n（℃以内）", 3.0, RED),
        ("液冷寿命\n提升（%）", 20.0, TEAL),
    ], x0=0.080, base_y=0.385, max_h=0.275, width=0.100, gap=0.070,
        scale=25.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "PUE：风冷约 1.5，液冷冷到 1.1 以下", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "若 IRR 对比：风冷方案 13%（10 年），液冷方案 15%（12 年）——初装更贵、运营更好。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_温差决定寿命")


def fig3():
    fig, ax = page(
        "格局与毛利",
        "国内卷毛利，海外赚利润",
        source="来源：三个皮匠报告 2026；公司公开信息。",
        punch="全是“配套小件”，但有的能赚钱。",
        foot="说明：企业为整体或分区域口径，含非储能业务。")

    columns(ax, [
        ("一超", RED, "30%—35%",
         "国内储能液冷\n市占率。\n\n大储项目\n渗透率超 70%。\n\n唯一具备全链条\n自研能力。",
         "壁垒", "认证 + 可靠性\n+ 全链条。"),
        ("财务", NAVY, "52.64% / 23.83%",
         "某头部企业\n2025 年海外\n毛利率 52.64%，\n国内 23.83%。\n\n另一家境外\n毛利率 28.42%，\n境内 20.4%。",
         "含义", "海外溢价\n明显。"),
        ("成本占比", TEAL, "2%—4%",
         "温控在储能\n系统总成本里\n占比很低。\n\n电池约 55%，\nPCS 约 20%，\nBMS+EMS 约 11%。",
         "结果", "客户对价格\n不敏感。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_格局与毛利")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
