# -*- coding: utf-8 -*-
"""《储能建了 4.35 亿千瓦时，一年只被调用 915 小时》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "规模涨六成，小时涨十小时",
        "2026 年前三季度新型储能",
        source="来源：国家能源局发布会（2026-10-30）、储能网（2026）。",
        punch="装机可以靠投资堆出来，价值只能靠调用证明。",
        foot="说明：等效利用小时数为全国口径，省间差异较大。")

    kpi_row(ax, [
        ("装机规模", "1.67 亿千瓦", "4.35 亿千瓦时", NAVY),
        ("平均时长", "2.61 小时", "2030 目标 3 小时", TEAL),
        ("等效利用", "915 小时", "前三季度累计", RED),
        ("同比变化", "+10 小时", "装机同比 +63%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "广东的账本：一份价差，三层折扣", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("实时价差", "独立储能与抽蓄现货充放平均 0.2037 元/千瓦时"),
        ("全口径", "按充放电全口径结算，价差只有 0.1301 元/千瓦时"),
        ("结算规模", "放电 14.8 亿千瓦时，占全市场结算电量约 0.6%"),
        ("结算电费", "上半年合计 0.64 亿元，摊薄到每度只有几分"),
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
        "容量电价",
        "托底的钱，按小时折算",
        source="来源：吉林、新疆 2026 年储能价格政策文件；ESPlaza 测算。",
        punch="4 小时的项目，在 8 小时基准下只能拿一半。",
        foot="说明：容量电价按省制定，折算基准分 6 小时、8 小时等口径。")

    vbars(ax, [
        ("煤电基准\n（元/千瓦·年）", 330, SLATE),
        ("吉林储能\n（元/千瓦·年）", 330, NAVY),
        ("新疆储能\n（元/千瓦·年）", 165, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.135, gap=0.105,
        scale=360.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "吉林以 8 小时为基准、新疆以 6 小时为基准，4 小时项目都要打折", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位为元/千瓦·年；吉林 330 元按 8 小时折算后，4 小时项目实拿 165 元。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_容量电价")


def fig3():
    fig, ax = page(
        "时长对不上",
        "2 小时的电站，顶不了 6 小时的高峰",
        source="来源：公开政策与行业访谈整理。",
        punch="不是电池堆多了没用，是小时数对不上。",
        foot="说明：为行业结构性描述，不代表具体项目收益。")

    columns(ax, [
        ("2 小时", RED, "招标里的主力",
         "现货头两小时\n\n就把电放完了。\n\n后面四小时，\n\n还得别的机组顶。\n\n价差最厚那段\n已经过去。",
         "结果", "容量对上了，\n时长没对上。"),
        ("4 小时", NAVY, "长时的门槛",
         "政策基准设在\n\n6 到 8 小时。\n\n4 小时按比例\n\n只拿一半到\n三分之二。\n\n想拿全额，\n要再往上走。",
         "代价", "造价更高，\n折算更薄。"),
        ("6 小时以上", TEAL, "路线还在选",
         "锂电仍占主力，\n\n液流、压空\n在长时上试。\n\n初始投资高、\n\n效率还在爬。\n\n匹配的是高峰\n持续时长。",
         "难点", "投得起，\n不一定赚得到。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三种时长")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
