# -*- coding: utf-8 -*-
"""《27家家电上市公司只有4家双增，三巨头拿走90%利润》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "家电行业：增长、利润与排产",
        source="来源：南方企业新闻网（2026-12-25）、产业在线。",
        punch="三家拿走九成利润，四家实现双增。",
        foot="说明：为 2026 年前三季度上市公司口径。")

    kpi_row(ax, [
        ("家电上市公司", "27 家", "2026 年前三季度", NAVY),
        ("营利双增", "4 家", "仅 4 家营收、利润同增", RED),
        ("白电三巨头利润占比", "90%", "行业利润约九成归三巨头", SLATE),
        ("12 月三大白电排产", "3,150 万台", "一级能效占比超七成", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "一组反差的数字", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("大盘", "2026 年 1—9 月国内家电大盘零售额同比 -10.0%"),
        ("结构", "27 家上市公司中 20 家利润为正，仅 4 家营利双增"),
        ("集中", "白电三巨头拿下行业约 90% 的利润；多数企业营收、净利双降"),
        ("排产", "12 月空调、冰箱、洗衣机合计排产 3,150 万台，一级能效超七成"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "27 家",
        "27 家家电上市公司：盈利与双增（家）",
        source="来源：南方企业新闻网（2026-12-25）。",
        punch="27 家里，只有 4 家营利双增。",
        foot="说明：为 2026 年前三季度上市公司口径。")

    vbars(ax, [
        ("上市公司", 27, NAVY),
        ("利润为正", 20, SLATE),
        ("营利双增", 4, RED),
    ], x0=0.150, base_y=0.385, max_h=0.275, width=0.210, gap=0.130,
        scale=27.0, label_size=8.6, value_size=11.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "27 家中 20 家利润为正，但只有 4 家营利双增，白电三巨头拿走约 90% 利润",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "1—9 月国内家电大盘零售额同比 -10.0%；部分区域换新订单占比超过总销量 40%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_27家")


def fig3():
    fig, ax = page(
        "三层账",
        "大盘、头部、中小厂：谁在增长、谁在被挤",
        source="来源：南方企业新闻网（2026-12-25）、产业在线。",
        punch="总量在缩，利润在往头部集中。",
        foot="说明：为行业分工与结构梳理，不指向具体买卖判断。")

    columns(ax, [
        ("大盘", NAVY, "-10.0%",
         "2026 年 1—9 月\n国内家电大盘\n零售额同比\n-10.0%；\n换新订单占比\n持续攀升，\n部分区域超\n总销量的 40%；\n总量收缩、\n结构升级并行。",
         "零售 -10%", "换新为主"),
        ("头部", RED, "约 90%",
         "27 家家电上市\n公司，20 家\n利润为正，\n仅 4 家营利\n双增；白电三\n巨头拿下行业\n约 90% 的\n利润；规模、\n渠道与能效\n优势叠加。",
         "拿走 90%", "差距在拉大"),
        ("中小厂", TEAL, "3,150 万台",
         "12 月三大白电\n排产 3,150\n万台；一级能效\n产品占比超\n七成；低能效\n产能被淘汰；\n中小厂降价换\n销量，配套厂\n被压工价。",
         "只剩七成", "降价换量"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
