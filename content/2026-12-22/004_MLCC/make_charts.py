# -*- coding: utf-8 -*-
"""《电容交期从40周拉到80周：AI机柜把缺口传到了光模块》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "MLCC：交期从 40 周拉到 80 周",
        source="来源：德意志银行（2026-12-15）、集邦咨询（2026-12）、行业数据（2026-10）。",
        punch="一颗几毛钱的电容，要排一年半。",
        foot="说明：交期为分销渠道跟踪与机构口径，因料号差异很大。")

    kpi_row(ax, [
        ("MLCC 交期", "80周", "德银 12 月分销跟踪", RED),
        ("价格", "环比续涨", "1500+ 料号，远超常态", NAVY),
        ("缺口范围", "GPU→光模块", "主板到通信用特规品", TEAL),
        ("缺口延续", "2027H1", "集邦咨询预估", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么电容会缺成这样", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("用量翻倍", "AI 机柜几十相供电，每相都要电容滤波储能"),
        ("范围扩散", "GPU 主板→CPU 周边→交换机→光模块特规品"),
        ("产能封顶", "村田高端订单达产能两倍，三星电机满载"),
        ("替代难", "换料号要重做可靠性验证，客户不敢随便换"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.158, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "交期翻倍",
        "MLCC 交期，从正常到 12 月",
        source="来源：行业数据（2026-10）、德意志银行（2026-12-15）。",
        punch="正常 8—12 周，现在 80 周。",
        foot="说明：单位周，正常取 8—12 周中值；均为行业跟踪口径。")

    vbars(ax, [
        ("正常水平\n（周）", 10, SLATE),
        ("2026 年 10 月\n（周）", 52, NAVY),
        ("2026 年 12 月\n（周）", 80, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.140, gap=0.105,
        scale=90.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "正常 8—12 周，10 月约 52 周，12 月 80 周", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "今天下单，货要到 2028 年才能到；一颗电容排期比芯片还长。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_交期翻倍")


def fig3():
    fig, ax = page(
        "三层账",
        "谁在抢电容，谁被挤",
        source="来源：公开报道与机构数据整理。",
        punch="越便宜的必需品，缺货时越容易涨。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("日韩大厂", NAVY, "先保 AI",
         "村田高端订单\n达产能两倍，\n三星电机天津\n工厂满载。日\n韩龙头把产能\n转向 AI 和通\n信特规品。",
         "排优先", "高容品利润\n厚，通用品\n靠后。"),
        ("分销与客户", RED, "交期 80 周",
         "12 月价格环\n比续涨；通用\n品部分料号\n涨 50%—70%；\n交付周期拉\n长，客户只能\n提前锁量。",
         "被卡", "单价低、非\n买不可，涨\n价易传导。"),
        ("AI 需求", TEAL, "从主板到光模块",
         "缺口先从 GPU\n主板开始，扩\n到 CPU 周边\n电源线路，再\n到交换机、加\n速卡、光模块\n特规品。",
         "扩散", "缺口延续到\n2027 上半\n年。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
