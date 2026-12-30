# -*- coding: utf-8 -*-
"""《一颗电感涨了111.7%：明年要3亿颗，产能只有6千万》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "AI 服务器电感：涨幅与缺口",
        source="来源：行业研究报告（2026-12）、公开报道（2026-12）。",
        punch="最高涨幅 111.7%，缺口是倍数级。",
        foot="说明：涨幅为行业统计口径，不同规格与客户存在差异。")

    kpi_row(ax, [
        ("村田电感提价", "15%—35%", "2026 年 4 月 1 日起", NAVY),
        ("AI 高频叠层电感", "涨超 100%", "年初至今", RED),
        ("单一型号涨幅", "111.7%", "LQG15HS10NJ02D", RED),
        ("TLVR 明年需求", "3—4 亿颗", "2026 年底产能 6—7 千万颗", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么 AI 机柜要更多、更贵的电感", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("用量", "GPU 供电相数从几相涨到几十相，每一相一颗电感"),
        ("规格", "电压更低、电流更大，电感要低损耗、低高度、耐高温"),
        ("结构", "TLVR 耦合电感 + 垂直供电，把电源挪到芯片背面，单颗价值翻倍"),
        ("瓶颈", "高端磁粉、绕线精度、客户认证都要时间，产量短期上不来"),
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
        "三档涨幅",
        "2026 年电感产品价格涨幅（%）",
        source="来源：行业研究报告（2026-12）。",
        punch="普通消费档温和，AI 档翻倍。",
        foot="说明：村田电感为全线提价区间；AI 高频叠层电感为年初至今统计。")

    vbars(ax, [
        ("村田电感\n全线提价", 35, NAVY),
        ("AI 高频\n叠层电感", 100, TEAL),
        ("单一型号\nLQG15HS", 111.7, RED),
    ], x0=0.140, base_y=0.385, max_h=0.275, width=0.200, gap=0.150,
        scale=120.0, label_size=7.6, value_size=10.5, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "涨的不是全部电感，是 AI 服务器用的高频叠层那一档",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "普通消费类电感涨幅温和；高端规格交期拉长、溢价扩大。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三档涨幅")


def fig3():
    fig, ax = page(
        "三层账",
        "电感这条链：上游材料、中游元件、下游电源",
        source="来源：行业研究报告（2026-12）、公开报道（2026-12）。",
        punch="缺的是高端产能，不是电感。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("上游", NAVY, "材料",
         "高频低损耗磁粉、\n磁芯、铜线；\n高端材料配方与\n烧结工艺决定损耗；\n日系厂商积累深，\n国产在消费类已做，\n高端仍在爬坡。",
         "门槛", "材料决定损耗"),
        ("中游", RED, "元件",
         "叠层电感、绕线\n电感、一体成型\n电感；AI 用大电流、\n低高度、TLVR 结构；\n扩产受设备与工\n艺限制，认证要\n半年到一年多。",
         "卡点", "认证与良率"),
        ("下游", TEAL, "电源",
         "GPU 板卡多相供电\n模块；相数越堆\n越多，单颗价值\n随方案升级；\n客户一旦设计定\n型，短期不换供\n应商。",
         "结果", "交期拉长、涨价"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
