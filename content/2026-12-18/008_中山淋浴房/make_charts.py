# -*- coding: utf-8 -*-
"""《中山一个产业带占中高端淋浴房八成，行业却没有强制标准》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "制造强、标准弱",
        "中山淋浴房的四个数",
        source="来源：中山日报（2026-10-27）、三个皮匠报告（2026）、行业协会会议记录（2026-09）。",
        punch="制造能让你卖遍全球，标准和品牌才能让你卖上价。",
        foot="说明：份额为行业报告与协会口径，集群规模与年产值口径不同。")

    kpi_row(ax, [
        ("中高端份额", "80% 以上", "国内外中高端市场", RED),
        ("出口占比", "约 40%", "占全国淋浴房出口", NAVY),
        ("生产企业", "230 多家", "核心配套 150 多家", TEAL),
        ("集群规模", "约 100 亿元", "年产值口径超 200 亿", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么标准立不起来", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("门槛", "没有强制认证、没有生产许可，准入门槛较低"),
        ("分级", "按密封胶条老化、耐腐蚀、耐久、密封性分 5A/4A/3A"),
        ("痛点", "只执行行业标准，各地执行不一致，低价内卷"),
        ("压力", "美国要 SGCC 认证且半年复检，编码各产区不一"),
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
        "国产已经赢了价格战",
        "中高端却还在爬墙",
        source="来源：尚普咨询（2026）、三个皮匠报告（2026）。",
        punch="最怕的不是贵，是没法比。",
        foot="说明：国产/进口为消费市场份额，中高端份额为中山产业带口径。")

    vbars(ax, [
        ("国产品牌\n（%）", 87, NAVY),
        ("进口品牌\n（%）", 13, SLATE),
        ("中山中高端\n（%）", 80, RED),
    ], x0=0.115, base_y=0.385, max_h=0.275, width=0.135, gap=0.110,
        scale=100.0, label_size=7.8, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "主力价格带 245—2,299 元；进口在 3,380 元以上销量不足 2%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位 %，口径分别为市场份额与产业带份额，柱高按 100 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_份额")


def fig3():
    fig, ax = page(
        "三种角色",
        "谁在补标准这一课",
        source="来源：公开资料整理。",
        punch="下一个十年，比的是谁被世界标准承认。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("配套厂", NAVY, "吃交期与密度",
         "玻璃深加工、\n\n五金、胶条、\n型材都在旁边。\n\n常规系列\n\n现货化，改款有\n模版，交期\n\n压到 15 天。",
         "壁垒", "不是一家强，\n是一条带密。"),
        ("出海企业", RED, "认证是硬门槛",
         "美国要 SGCC\n\n认证，且每半年\n复检一次。\n\n海关编码\n\n各产区不一致，\n\n通关退税有风险。",
         "现实", "卖出去不难，\n被规则接受难。"),
        ("渠道与标准", TEAL, "从价格到价值",
         "国补、存量\n\n翻新带来需求。\n\n质量分级\n\n自愿参与：\n5A、4A、3A。\n\n装配式与智能\n是高毛利方向。",
         "方向", "看得见差别，\n才卖得上价。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三种角色")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
