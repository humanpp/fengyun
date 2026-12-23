# -*- coding: utf-8 -*-
"""《深圳造了全球七成消费无人机，一小时配齐所有零件》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "一小时车程，全部配齐",
        "深圳无人机产业的四个数",
        source="来源：行业白皮书（2026）、深圳龙华政府在线（2026）。",
        punch="最深的护城河，是“什么都能在这里配齐”。",
        foot="说明：份额为第三方机构口径，统计范围（消费级/工业级）不同。")

    kpi_row(ax, [
        ("消费级份额", "全球约 70%", "深圳制造", RED),
        ("工业级份额", "全球约 50%", "深圳制造", NAVY),
        ("中国出货占比", "全球约 68%", "以深圳为核心的集群", TEAL),
        ("配齐时间", "1 小时车程", "关键材料与核心零部件", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "零件从哪来", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("凤岗", "282 家高新企业、近 600 家规上企业，做电机与桨叶"),
        ("东莞", "全国无人机零配件近七成产自这里"),
        ("华强北", "近 2,000 家企业，上午设计下午打样次日量产"),
        ("南山", "无人机产业链产值约 400 亿元"),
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
        "份额",
        "全球七成，工业级一半",
        source="来源：行业白皮书（2026）。",
        punch="造得出来只是门票，飞得成规模才是生意。",
        foot="说明：三根条均为全球份额口径，分别对应消费级、工业级与整体出货。")

    vbars(ax, [
        ("消费级\n（%）", 70, RED),
        ("工业级\n（%）", 50, NAVY),
        ("出货占比\n（%）", 68, TEAL),
    ], x0=0.115, base_y=0.385, max_h=0.275, width=0.135, gap=0.110,
        scale=80.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "亚太占全球市场 42.6%，北美 24.1%；美国放宽 25 公斤以下超视距试点", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位为 %，口径分别为消费级份额、工业级份额、全球出货占比。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_份额")


def fig3():
    fig, ax = page(
        "三种角色",
        "谁在把想法变成能飞的东西",
        source="来源：公开资料整理。",
        punch="空域规则由谁定，飞行服务由谁跑。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("零件厂", NAVY, "旧产能改造而来",
         "做过手机零件、\n\n玩具电机的厂，\n\n改一改就能做\n\n微型电机、桨叶、\n飞控电路板。\n\n东莞零配件\n\n近七成产自这里。",
         "优势", "工人本来就\n会做这一行。"),
        ("整机厂", RED, "靠密度与速度",
         "1 小时车程\n\n100% 配齐。\n\n华强北：上午设计、\n\n下午打样、\n次日量产、\n\n一周出海。\n\n试错成本极低。",
         "变化", "增量在入门款\n与行业机型。"),
        ("场景服务", TEAL, "飞得成才算",
         "龙华航线 145 条，\n\n物流 84 条。\n\n上半年飞行\n\n近 20 万架次，\n\n同比 +60%；\n\n医疗配送超 81 万份。",
         "关键", "先放松空域，\n先建起降点。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三种视角")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
