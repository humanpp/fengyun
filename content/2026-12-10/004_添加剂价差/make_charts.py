# -*- coding: utf-8 -*-
"""《电解液里的一种添加剂，现货 22 万，长协 5 万》配套图表

事实口径：
  · 2026-08-10 电池级 VC 23 万元/吨、FEC 8 万元/吨；长协与工业级约 5 万元/吨。
  · VC 年度涨幅 220.33%；储能添加比例 4%—6%。
  · 有效产能 2025/2026：VC 7.9/11.4 万吨；需求 11.0 万吨。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, vbars)


def fig1():
    fig, ax = page(
        "两个价格",
        "同一种添加剂，两个市场",
        source="来源：证券日报 2026-08-14；SMM 数据；Guidechem 产业分析 2026-12。",
        punch="有长约的按 5 万拿货，没长约的按 22 万抢货。",
        foot="说明：两者为不同合约口径，不是同一产品的两个成交价。")

    kpi_row(ax, [
        ("电池级现货价", "23 万元", "2026 年 8 月 10 日", RED),
        ("长协与工业级", "约 5 万元", "年度锁量协议", NAVY),
        ("年度涨幅", "220%", "自 2025 年四季度启动", TEAL),
        ("产能利用率", "98.41%", "头部添加剂企业", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "四倍价差说明的不是需求好", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("现货", "能立刻提走的电池级货量极小，价格由「谁更急」决定。"),
        ("长协", "年度锁量、价格随成本走，能承诺吨数的客户才谈得到。"),
        ("关键", "长协把未来新增产能提前占住，现货市场就没货可流。"),
        ("一句话", "名义产能够，产能的分配已经做完了。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_两个价格")


def fig2():
    fig, ax = page(
        "三道门槛",
        "为什么建了厂也来不及",
        source="来源：证券日报 2026-08-14；我的钢铁网 2026-12-04。",
        punch="审批慢、提纯难、爬坡久，三样都不受企业自己控制。",
        foot="说明：审批与爬坡周期为行业通行口径，各地差异较大。")

    columns(ax, [
        ("第一道", RED, "审批",
         "高危精细化工品\n安全环保两道关\n多地新增产能收紧\n环评公示到投产两三年",
         "最慢的一段", "项目落不了地\n钱也进不来"),
        ("第二道", NAVY, "提纯",
         "电池级与工业级\n差着几个数量级\n同样的反应釜\n靠工艺积累不靠设备",
         "最难的一段", "做得出来\n不等于做得稳"),
        ("第三道", TEAL, "爬坡",
         "投料调温控压提纯\n每个参数重新摸\n从投料到出合格品\n通常要几个月",
         "最容易被低估", "产线建起来\n不等于能出货"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_三道门槛")


def fig3():
    fig, ax = page(
        "产能追上来了吗",
        "VC 的有效产能与需求（万吨）",
        source="来源：机构测算，经财联社 2026-03-30 报道。",
        punch="11.4 万吨对 11.0 万吨，数字够了，时间不够。",
        foot="说明：有效产能为机构测算口径，实际产出可能低于该值。")

    vbars(ax, [
        ("2025 年产能", 7.9, SLATE),
        ("2026 年产能", 11.4, NAVY),
        ("2026 年需求", 11.0, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.130, gap=0.105,
        scale=11.4, label_size=8.6, value_size=12.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "为什么数字平衡、现货还紧", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "一是新增产能多在 2026 年底到 2027 年上半年落地，二是投产到达产还要几个月，三是储能添加比例高、需求增速快。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_产能追上来了")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
