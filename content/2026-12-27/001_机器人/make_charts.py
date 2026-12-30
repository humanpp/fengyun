# -*- coding: utf-8 -*-
"""《人形机器人下线5000台，宇树一款就下线1万多台》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "人形机器人：下线与产能",
        source="来源：东方财富（2026-12-26）、华尔街见闻（2026-12-26）。",
        punch="下线 5000 台，不等于交付 5000 台。",
        foot="说明：下线量不等于交付量、验收量或销售收入。")

    kpi_row(ax, [
        ("优必选累计下线", "5,000 台", "工业人形机器人，12 月 26 日宣布", RED),
        ("宇树 G1 累计下线", "1—2 万台", "发布两年半，媒体报道口径", NAVY),
        ("优必选万台级工厂", "2026 年 9 月", "超级智慧工厂投产", SLATE),
        ("产业链 2027 年预期", "15—20 万台", "条件达标可上修至 25—30 万台", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "三个容易混在一起的概念", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("下线", "优必选 2023 年首台 → 2025 年 1,000 台 → 2026 年 12 月 5,000 台"),
        ("落地", "G1-D 进入汽配工厂，取件、送料、上下料试点"),
        ("交付", "工业客户按工位付费，要看连续作业数据与复购"),
        ("瓶颈", "谐波减速器新签订单涨价；温升（散热）是第一硬约束"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "下线三节点",
        "优必选工业人形机器人累计下线量（台）",
        source="来源：东方财富（2026-12-26 经济简报）。",
        punch="三年：1 台 → 1,000 台 → 5,000 台。",
        foot="说明：累计下线口径，包含 Walker S 系列、Cruzr 系列等。")

    vbars(ax, [
        ("2023 年首台", 1, SLATE),
        ("2025 年第 1000 台", 1000, NAVY),
        ("2026 年 12 月", 5000, RED),
    ], x0=0.150, base_y=0.385, max_h=0.275, width=0.210, gap=0.130,
        scale=5000.0, label_size=7.8, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "2023 年首台 Walker S → 2025 年第 1,000 台 → 2026 年 12 月累计 5,000 台",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "2026 年 9 月万台级工厂投产；宇树 G1 发布两年半累计下线约 1—2 万台。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_下线三节点")


def fig3():
    fig, ax = page(
        "三层账",
        "整机、零部件、设备：谁先赚钱",
        source="来源：东方财富、华尔街见闻（2026-12-26）。",
        punch="整机在烧钱，零部件和设备先赚钱。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("整机", NAVY, "5,000 台",
         "优必选累计\n下线 5,000 台；\n宇树 G1 约\n1—2 万台；\n2026 年 9 月\n万台级工厂\n投产；客户按\n工位付费，\n复购看连续\n作业数据。",
         "下线≠交付", "产能已就位"),
        ("零部件", RED, "涨价",
         "谐波减速器在\n新签订单中\n涨价；行星\n滚柱丝杠、\n空心杯电机、\n传感器需求\n随整机放量；\n温升是硬约束，\n散热方案在\n验证。",
         "零部件涨价", "先于整机赚钱"),
        ("设备", TEAL, "机床",
         "特斯拉 12 月\n23 日获批收购\n德国埃马克\n部分资产，\n涵盖高精度\n机床、激光\n加工设备；\n造机器人\n先要升级\n造机器的\n机器。",
         "造机器的机器", "设备先行"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
