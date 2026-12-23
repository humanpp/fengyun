# -*- coding: utf-8 -*-
"""《国内一吨钨58万，出了海关卖到160万：差在哪》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "钨：国内与欧洲的价差",
        source="来源：中国钨业新闻网（2026-12-14 至 12-17）。",
        punch="同一种金属，隔着一道海关，两个价。",
        foot="说明：按公开报价折算，未计运费、税费与许可成本。")

    kpi_row(ax, [
        ("国内APT", "54—58万", "元/吨，12 月中旬", RED),
        ("欧洲APT", "154—173万", "元/吨，折人民币", NAVY),
        ("钨精矿", "34—38万", "55% 品位，元/标吨", TEAL),
        ("钨粉", "82—85万", "元/吨", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "价差是怎么来的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("管制", "2025 年 2 月起，APT 等部分钨产品实施出口管制"),
        ("集中", "中国是全球最大钨生产国与出口国，海外矿小且品位低"),
        ("抢货", "12 月 6 日芝商所钨期货首笔成交 2,715 美元/吨度"),
        ("内冷", "国内下游按需采购、年底回笼资金，价格僵持"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.120, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "两个市场",
        "仲钨酸铵（APT）每吨价格",
        source="来源：中国钨业新闻网（2026-12-14 至 12-17）。",
        punch="国内 58 万，欧洲 160 万。",
        foot="说明：单位万元/吨；欧洲按 2,600—2,930 美元/吨度折算。")

    vbars(ax, [
        ("国内APT\n（万元/吨）", 58, SLATE),
        ("欧洲APT\n（万元/吨）", 160, RED),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.160, gap=0.170,
        scale=180.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "欧洲报价折人民币 154 万到 173 万吨，比国内高出近两倍", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "首笔期货成交价 2,715 美元/吨度，折人民币约 160 万元一吨。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_两个市场")


def fig3():
    fig, ax = page(
        "三层账",
        "钨这条链谁在受益，谁在承压",
        source="来源：公开报道与行业资料整理。",
        punch="卡在门口的，才有溢价。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("矿端", NAVY, "挺价",
         "55% 钨精矿\n34—38 万元/标吨\n大企挺价，贸易\n商议价能力弱，\n市场价差明显。",
         "成本底", "下有成本支撑\n上有需求压力。"),
        ("冶炼", RED, "两个价",
         "国内 APT 54—58 万，\n欧洲折人民币 154\n万到 173 万。出口\n要许可、有配额，\n不是想卖就能卖。",
         "价差", "能不能卖出去\n不由自己说了算。"),
        ("下游", TEAL, "两头挤",
         "硬质合金刀具、钻\n头、模具、光伏钨\n丝。日企刀具宣布\n明年提价，废钨承\n压，持货商变现。",
         "承压", "锁原料、提回收\n比、优化设计。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
