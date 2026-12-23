# -*- coding: utf-8 -*-
"""《铜涨到十万，一个水龙头近半成本是铜，毛利只剩 25%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "一半的钱压在铜上",
        "2026 年水龙头行业的四个数",
        source="来源：嘉世咨询（2026-11）、智研咨询（2026-06）。",
        punch="铜价你管不了，能改的只有卖的东西里有多少不是铜。",
        foot="说明：铜价取 2026 年 5 月月均期货价；毛利率为中低端口径。")

    kpi_row(ax, [
        ("铜价", "10.29 万元/吨", "同比 +31.94%", RED),
        ("铜的占比", "近一半", "物料成本口径", NAVY),
        ("中低端毛利", "25%—30%", "行业平均 22%—25%", SLATE),
        ("国内市场规模", "265.2 亿元", "占卫浴五金 33.4%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么涨价转嫁不出去", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("渠道", "2025 年零售端占比已达 81.7%，精装集采大幅收缩"),
        ("格局", "前十市占 28.5%，七成市场在中小企业和区域品牌手里"),
        ("产品", "基础款功能差别小，消费者只比价格"),
        ("成本", "原材料占生产成本 50%—80%，铜一动全表都动"),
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
        "集中度对比",
        "中国前十只有 28.5%",
        source="来源：GEP Research《全球水暖卫浴行业发展及咨询报告（2026）》。",
        punch="七成市场还在中小厂手里，价格就没人守得住。",
        foot="说明：为行业前十大企业市占率，口径为对应国别市场。")

    vbars(ax, [
        ("中国\n（%）", 28.5, RED),
        ("日本\n（%）", 52.3, NAVY),
        ("德国\n（%）", 47.1, TEAL),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=60.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "差距意味着还会继续整合，也意味着还会淘汰一批只做便宜货的厂", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条为各国行业前十市占率，单位 %；柱高按 60 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_集中度")


def fig3():
    fig, ax = page(
        "把成本项变成功能项",
        "铜之外的三块肉",
        source="来源：公开行业报告整理。",
        punch="卖的不是铜，是功能和体验。",
        foot="说明：为行业趋势描述，不代表具体企业与项目。")

    columns(ax, [
        ("智能", NAVY, "1200 亿元的盘子",
         "智能卫浴销售额\n\n突破 1,200 亿元，\n占整体 24.7%。\n\n智能坐便器\n渗透率约 25%。\n\n增长快于\n传统陶瓷件。",
         "门槛", "电子、传感、\n软件都要会。"),
        ("适老", RED, "空白的高毛利区",
         "恒温防烫、\n\n轻力按键、\n无障碍设计。\n\n老龄家庭\n\n正在变大，\n\n但做得好的\n产品还很少。",
         "特点", "靠设计，\n不靠铜。"),
        ("表面", TEAL, "PVD 与节水",
         "PVD 质感表面\n\n是无铬电镀的\n替代方向。\n\n一级水效是\n\n补贴硬门槛，\n\n节水花洒补贴\n15%—20%。",
         "意义", "让消费者\n看得见差别。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三条路")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
