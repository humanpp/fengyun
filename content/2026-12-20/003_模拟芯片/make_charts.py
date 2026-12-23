# -*- coding: utf-8 -*-
"""《十多家芯片厂年底发涨价函：一颗几毛钱的电源芯片也要排队》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "年底这轮芯片涨价，涨的是老芯片",
        source="来源：上海证券报（2026-12-12）、公开报道、德意志银行（2026-12）。",
        punch="不是最贵的芯片在涨，是最好用的芯片在涨。",
        foot="说明：涨价函为厂商对客户报价，交期为分销跟踪口径。")

    kpi_row(ax, [
        ("发涨价函公司", "10余家", "10 月以来统计", RED),
        ("意法半导体", "年内4轮", "新价 2027-01-01 生效", NAVY),
        ("成熟制程交期", "30周", "部分一体化大厂", TEAL),
        ("模拟器件涨幅", "15%—25%", "AI 与数据中心相关", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "三头成本，一起压到几毛钱的芯片上", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("晶圆代工", "8 英寸产线年内调价 5%—20%，交期拉长"),
        ("封装测试", "存储封测与通用封测涨一成到三成"),
        ("材料能源", "键合丝、引线框架跟着铜金价格走"),
        ("结果", "净利率个位数，几分钱成本就抹平利润"),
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
        "国科微涨价函",
        "不按百分比，按颗加美元",
        source="来源：国科微涨价函（2026-10-22，转引自公开报道）。",
        punch="三档裸芯片，每颗加价 0.5 到 1.5 美元。",
        foot="说明：合封用裸芯片，单位美元/颗。")

    vbars(ax, [
        ("64M\n（美元）", 0.5, SLATE),
        ("128M\n（美元）", 1.0, NAVY),
        ("256M\n（美元）", 1.5, RED),
    ], x0=0.130, base_y=0.385, max_h=0.275, width=0.130, gap=0.120,
        scale=1.6, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "按颗加价，等于告诉客户：换到哪家都一样贵", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "过去写上调百分之几，现在直接写美元，计价方式跟着供给一起变硬。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_裸芯片加价")


def fig3():
    fig, ax = page(
        "三层账",
        "这轮涨价谁在承受",
        source="来源：公开报道与行业资料整理。",
        punch="价格不是门槛，拿得到货才是。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("芯片原厂", NAVY, "四轮调价",
         "恩智浦第三\n\n轮，意法半\n\n导体第四轮\n\n调价，微芯\n\n跟涨，新价\n\n明年生效。\n",
         "锁合约", "提前把明\n年成本锁进\n大衣。"),
        ("中小买家", RED, "加价拿现货",
         "长约客户先\n\n保，大客户\n\n再保。中小\n\n厂去现货市\n\n场加价，拿\n\n不到就改方\n\n案。",
         "排队", "不是嫌贵\n是排不上。"),
        ("国产替代", TEAL, "送样变多",
         "客户愿意试\n\n国产料，不\n\n是突然偏好，\n\n是海外料交\n\n期太长，不\n\n得不试。",
         "窗口", "先拿资格\n再谈价格。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
