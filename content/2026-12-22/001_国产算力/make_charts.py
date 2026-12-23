# -*- coding: utf-8 -*-
"""《华为称昇腾份额已超英伟达：大厂2027预算转向国产》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, flow)


def fig1():
    fig, ax = page(
        "四个数",
        "国产算力：份额、预算、集群",
        source="来源：智通财经（2026-12-21）、公开报道。",
        punch="从实验室的备份，变成预算表里的选项。",
        foot="说明：份额为华为统计口径，交付规模为厂商公开信息。")

    kpi_row(ax, [
        ("大厂 2027 预算", "转向国产", "腾讯、阿里、字节", RED),
        ("昇腾中国份额", "超英伟达", "华为统计口径（徐直军）", NAVY),
        ("摩尔线程集群", "2万卡", "已交付并点亮", TEAL),
        ("平头哥超节点", "10万卡", "中卫可用区，单集群", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么是现在转向国产", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("买不到", "高端 AI 芯片供应限制持续收紧"),
        ("等不起", "2027 年预算今年底要定，算力要按年排"),
        ("多一条路", "不愿把全部算力押在单一供应商身上"),
        ("在补课", "单卡、软件生态、先进封装产能仍有差距"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.168, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "三个节点",
        "从交付到点亮",
        source="来源：智通财经（2026-12-21）。",
        punch="能开机、能用、能交付，比参数更重要。",
        foot="说明：为公开报道节点，不指向具体项目细节。")

    flow(ax, [
        ("芯片", "昇腾/真武/MTT", NAVY),
        ("集群", "2万卡/10万卡", TEAL),
        ("训练推理", "大模型跑起来", RED),
        ("2027 预算", "国产占一席", SLATE),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025)

    card(ax, 0.045, 0.290, 0.900, 0.270, LIGHT, face="white")
    ax.text(0.068, 0.532, "三种活法", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.514, 0.514], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("做规模", "超节点与万卡集群，用互连和调度补单卡差距"),
        ("做专用", "通智一体小站，通信基站加边缘智算"),
        ("做生态", "编译器、算子库、框架适配、模型迁移工具"),
        ("补短板", "高端制造与先进封装产能仍受上游约束"),
    ]
    y = 0.474
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.168, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.048

    save(fig, "图2_三个节点")


def fig3():
    fig, ax = page(
        "三层账",
        "谁受益，谁被挤",
        source="来源：公开报道与行业资料整理。",
        punch="大厂多花的钱，是一份保险。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("国产芯片厂", NAVY, "拿到订单",
         "华为昇腾、\n阿里平头哥、\n摩尔线程等\n进入 2027 采\n购清单。交\n付、点亮、\n开放超节点。",
         "上桌", "从备份变成\n选项。"),
        ("配套链路", RED, "跟着放量",
         "万卡集群不止\n要芯片，还要\n交换机、光模\n块、高速铜缆、\n电源、液冷。\n每上一个大\n项目都放量。",
         "受益", "盯项目节点\n比盯参数有\n用。"),
        ("大厂与海外", TEAL, "一边备份一边省",
         "同一套模型要\n适配两套硬\n件、养两支团\n队，短期是成\n本；海外芯片\n代理集成商被\n挤。",
         "换路", "短期成本，\n长期保险。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
