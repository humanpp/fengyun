# -*- coding: utf-8 -*-
"""《车规内存一年涨4倍：一台智驾车多出数百美元成本》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "车规存储：涨得最猛的那一类",
        source="来源：汽车人传媒（2026-12-22）、博世公开表述（2026-11）。",
        punch="一颗存储芯片，顶穿一辆车的成本表。",
        foot="说明：价格为行业测算与媒体口径，因规格、客户差异较大。")

    kpi_row(ax, [
        ("车规内存单价", "16美元/GB", "年初约 3 美元，+400%+", RED),
        ("博世新增成本", "数十亿欧元", "DDR 涨价一项", NAVY),
        ("高端智驾供货", "<50%", "存储芯片满足率", TEAL),
        ("普涨品类", "5%—20%", "微控制器、功率、模拟", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么汽车也躲不开", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("用量涨", "座舱多屏、智驾加传感器、哨兵与 OTA，都在吃存储"),
        ("供给让", "三巨头把高端产能先给 AI 服务器与高带宽内存"),
        ("换不了", "车规认证与整车标定要一到三年，比等涨价还长"),
        ("传给谁", "一级供应商先垫，再传到车企与车价"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.158, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "价格翻了几倍",
        "车规内存单价，年初与年末",
        source="来源：汽车人传媒（2026-12-22）一线产业测算。",
        punch="一年前 3 美元一 GB，现在 16 美元。",
        foot="说明：单位美元/GB，行业测算口径。")

    vbars(ax, [
        ("年初\n（美元/GB）", 3, SLATE),
        ("年末\n（美元/GB）", 16, RED),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.160, gap=0.170,
        scale=18.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "车规内存年内涨幅超过 400%，而普通汽车芯片只涨 5%—20%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "博世一项多出数十亿欧元成本，高端智驾车存储满足率不到五成。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_价格翻了几倍")


def fig3():
    fig, ax = page(
        "三层账",
        "一颗存储芯片的账，谁在垫",
        source="来源：公开报道与行业信息整理。",
        punch="不是不想换，是换料比涨价还慢。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("存储原厂", NAVY, "先给 AI",
         "三星、SK 海\n力士、美光三\n家主导车规存\n储。2026 年\n下半年起高端\n产能转向 AI\n服务器与高带\n宽内存。",
         "排后面", "同一片晶圆，\n车规不如 AI。"),
        ("一级供应商", RED, "先垫成本",
         "博世单 DDR\n涨价一项，新\n增成本数十亿\n欧元。上游定\n价强、配额紧，\n下游车企按年\n压价。",
         "两头挤", "差价只能自\n己先扛。"),
        ("车企与车价", TEAL, "保交付要紧",
         "高端智驾车型\n存储满足率不\n到五成，交期\n数十周。车企\n只能锁货、改\n配置，成本进\n售价。",
         "落到车价", "产线停一天\n比涨价贵。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
