# -*- coding: utf-8 -*-
"""《碳酸锂涨到9.3万，旧磷酸铁锂电池却不涨价》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "四个数",
        "锂价在涨，铁锂废料没动",
        source="来源：我的钢铁网（2026-12-23/24）。",
        punch="含镍钴的涨了，含铁的那堆一分没涨。",
        foot="说明：价格为公开市场区间，取中间值。")

    kpi_row(ax, [
        ("电池级碳酸锂", "9.15—9.4 万元", "较前一日 +450 元", NAVY),
        ("磷酸铁锂极片粉", "14,630 元/吨", "持平", TEAL),
        ("磷酸铁锂电池粉", "8,345 元/吨", "持平", SLATE),
        ("三元极片粉", "66,950 元/吨", "+150 元", RED),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "同一个回收市场，两种计价法", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("三元废料", "按镍钴锂金属价乘“应付折扣”计价，折扣 76% 左右"),
        ("铁锂废料", "按“锂点价”计价，2.2%—2.5% 锂 3,550 元/锂点"),
        ("锂点未动", "锂盐一个月涨约 1 万，锂点价持平"),
        ("梯度分化", "钴酸锂极片粉 169,550 元、涨 250 元；铁锂不涨"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "回收报价",
        "12 月 23 日废料价格（元/吨）",
        source="来源：我的钢铁网（2026-12-23）。",
        punch="贫矿与富矿，价格差出五倍。",
        foot="说明：铁锂为电池粉/极片粉口径，三元为极片粉口径，取中间值。")

    hbars(ax, [
        ("磷酸铁锂电池粉", 8345, SLATE),
        ("磷酸铁锂极片粉", 14630, TEAL),
        ("三元电池粉", 45350, NAVY),
        ("三元极片粉", 66950, RED),
    ], x_right=0.860, y_top=0.740, step=0.076, bar_h=0.058,
        scale=75000, value_fmt="{:,.0f}", label_size=8.0, value_size=8.6)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.417, "同一天，谁在涨，谁没涨", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    rows = [
        ("在涨", "三元正极片 +100、极片粉 +150、电池粉 +50（元/吨）"),
        ("不涨", "磷酸铁锂正极片、极片粉、电池粉全线持平"),
        ("折扣", "三元黑粉应付折扣约 76%，较上周下调 1.5 个百分点"),
    ]
    y = 0.372
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.6, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.130, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.036

    save(fig, "图2_回收报价")


def fig3():
    fig, ax = page(
        "三层账",
        "旧电池的两种命运",
        source="来源：中国环境 APP、人民网（2026-12）。",
        punch="拆了是 8,000 元一吨的粉，不拆是每天多跑两单的换电柜。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("再生利用", NAVY, "拆成粉",
         "铁锂电池粉 8,345\n元/吨、极片粉\n14,630 元/吨；三\n元极片粉 66,950\n元/吨；重庆环锂\n项目总投资 106 亿\n元、年处理 15 万\n吨退役电池。",
         "贫矿", "铁锂靠回收率\n赚钱，不靠锂\n点。"),
        ("梯次利用", RED, "再用一次",
         "贵州嘉弘在贵州、\n广东投放近 1 万\n块梯次电池，收\n入近 1,000 万元；\n换电 40—50 秒，\n充电 4—5 小时；\n设计年回收 10\n万吨退役电池。",
         "再利用", "让电池多跑\n一段。"),
        ("资源安全", TEAL, "为什么还建",
         "我国 80% 的钴、\n70% 的锂和镍依赖\n进口；退役电池被\n称为“城市矿山”；\n环锂项目全部投产\n后年产 3 万吨电池\n级锂盐、6.5 万吨\n镍钴锰化合物。",
         "长账", "不是赚差价，\n是换资源。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
