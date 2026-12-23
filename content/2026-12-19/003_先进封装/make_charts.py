# -*- coding: utf-8 -*-
"""《CoWoS 涨价 20%，封装这块的毛利比 7 纳米制程还高》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "先进封装的四个数",
        "2026 年 CoWoS 的供需",
        source="来源：芯智讯、ZAKER、科技新报、东北证券测算。",
        punch="毛利率不比先进制程低，缺口还在两成。",
        foot="说明：产能与缺口为机构及供应链口径，非企业公告。")

    kpi_row(ax, [
        ("2026 月产能", "13万片", "2027 年预计 20 万片", RED),
        ("2026 缺口", "20%", "全行业产能仍不够", NAVY),
        ("交付周期", "52-78周", "下单要等一年半", TEAL),
        ("封装毛利率", "48%-55%", "代工在 50%-55%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么封装这块突然值钱", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("谁在排", "英伟达锁定 2026 年 80 万—85 万片，占一半以上"),
        ("为什么慢", "面积放大到 5 倍、14 倍光罩，厂房设备都要重做"),
        ("价格", "传报价上调 10%—20%，客户不砍价只要交期"),
        ("对比", "传统封测毛利 15%—25%，先进封装 48%—55%"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.152, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "月产能",
        "五年翻十几倍",
        source="来源：芯智讯、ZAKER（2026）。",
        punch="产能翻倍，缺口缩小得却很慢。",
        foot="说明：CoWoS 月产能，单位万片/月，2026 与 2027 为预估。")

    vbars(ax, [
        ("2025 年\n（万片）", 7, SLATE),
        ("2026 年\n（万片）", 13, NAVY),
        ("2027 年\n（万片）", 20, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=22.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "2022 年只有 1.2 万—1.5 万片，2027 年有望到 20 万片", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条为台积电 CoWoS 月产能口径，柱高按 22 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_月产能")


def fig3():
    fig, ax = page(
        "三段利润",
        "谁吃厚利，谁接外溢",
        source="来源：公开研报与行业资料整理。",
        punch="紧的那一段吃 55%，松的那一段吃 15%。",
        foot="说明：毛利率为行业与机构测算口径，不指向具体企业。")

    columns(ax, [
        ("晶圆厂", NAVY, "吃厚利",
         "5 倍光罩\n已量产。\n\n14 倍在\n2028 年。\n\n毛利率\n\n48%—55%。\n\n客户不 \n砍价。",
         "核心", "别人做不了\n才收得上价。"),
        ("封测厂", RED, "接外溢",
         "台积电排不下，\n\n订单往外溢。\n\n先进封装\n报价上调\n\n最高超 20%。\n\n传统封测\n\n毛利 15%—25%。",
         "分化", "头部景气，\n中小掉队。"),
        ("设备厂房", TEAL, "两道墙",
         "设备交期由\n3—6 个月\n\n拉到 6—8 个月。\n\n旧面板厂\n被抢着买，\n\n高层高、\n大承重正好。",
         "瓶颈", "能放机器的\n地方更缺。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三段利润")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
