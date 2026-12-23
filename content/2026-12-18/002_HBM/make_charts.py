# -*- coding: utf-8 -*-
"""《HBM4 报价涨三倍，一克服务器内存比黄金还贵》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "按代际定价，不按成本",
        "2026 年 HBM 的四个数",
        source="来源：中国经济新闻网（2026-10-12）、证券时报网（2026）。",
        punch="涨得最狠的不是最先进的，是已经过时的。",
        foot="说明：报价与市场预测为机构口径，不同机构统计范围有差异。")

    kpi_row(ax, [
        ("HBM4 报价", "4—5 美元/Gb", "约为 HBM3E 三倍", RED),
        ("单颗价格", "100—180 美元", "HBM3E 约 50 美元", NAVY),
        ("HBM 市场", "546 亿美元", "2026 年 +58%", TEAL),
        ("产能缺口", "50%—60%", "2026 年维持", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么整条链一起涨", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("虹吸", "HBM 占晶圆产能 20%→30%，每升 1 点压缩消费级 3 点"),
        ("供给", "2026 年全球 DRAM 晶圆产能净增仅约 1%"),
        ("库存", "原厂库存 2—4 周，交付周期超过 40 周"),
        ("上一代", "DDR4 也从 3.2 美元涨到超过 62 美元"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "3Q26 DRAM 营收",
        "三家合计超九成",
        source="来源：TrendForce（2026-12-01）。",
        punch="弃低就高不是策略，是毛利率 60% 对 30% 的算术。",
        foot="说明：为 2026 年第三季 DRAM 产业营收，单位亿美元。")

    vbars(ax, [
        ("三星\n（亿美元）", 728, NAVY),
        ("SK 海力士\n（亿美元）", 553.4, TEAL),
        ("美光\n（亿美元）", 397.5, RED),
    ], x0=0.115, base_y=0.385, max_h=0.275, width=0.135, gap=0.110,
        scale=800.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "份额：三星 37.8%、SK 海力士 28.7%、美光 20.6%；HBM 更集中", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位亿美元，为季度 DRAM 营收；柱高按 800 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三家营收")


def fig3():
    fig, ax = page(
        "三种角色",
        "谁吃肉，谁扛价",
        source="来源：公开资料整理。",
        punch="买不到，比买贵了更重要。",
        foot="说明：为结构性描述，不代表具体企业收益。")

    columns(ax, [
        ("原厂", NAVY, "拿长约定价",
         "HBM 毛利约 60%，\n\n消费级 DRAM\n20%—40%。\n\n三家里 HBM\n\n份额：50%\n33%、18%。\n\n长约锁到 2031。",
         "算盘", "产能往高毛利\n品类上搬。"),
        ("模组厂", RED, "赚库存与周转",
         "自有设计\n\n跟着涨价吃肉；\n\n模组分销\n赚库存差价。\n\n涨时舒服，\n\n跌时危险。\n\n有库存和没库存\n差别很大。",
         "风险", "这轮赚的是\n库存的钱。"),
        ("终端厂", TEAL, "替涨价买单",
         "手机里 DRAM\n\n已超过主控\n成为最贵单件。\n\nPC 内存、\n固态都在涨。\n\n能做的只有\n\n减配、提价、砍线。",
         "处境", "同样的钱，\n少买一档。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三种角色")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
