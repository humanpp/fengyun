# -*- coding: utf-8 -*-
"""《加锰能多跑 15%，为什么车厂只敢掺着用》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars, vbars)


def fig1():
    fig, ax = page(
        "白捡的 15%",
        "克容量没变，变的是电压",
        source="来源：行业公开资料、券商研报 2026。",
        punch="不增加锂、不增加镍钴、不改产线。",
        foot="说明：电压平台与能量密度为材料体系典型值，实际以电芯设计为准。")

    kpi_row(ax, [
        ("铁锂电压", "3.4 V", "一对电对：铁", GRAY),
        ("锰铁锂电压", "3.8 V", "多一对：锰", RED),
        ("能量密度", "+15%", "到 +20%", NAVY),
        ("装车方案", "掺混", "纯用还在小批量", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "能量从哪来", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("容量", "理论克容量约 170 毫安时/克，和铁锂一样。"),
        ("电压", "平均放电电压从 3.4 伏抬到约 3.8 伏。"),
        ("算式", "能量 = 容量 × 电压，所以提升全在电压上。"),
        ("代价", "电导率、锰溶出、压实密度，三道坎一起上。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.168, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_电压抬了04伏")


def fig2():
    fig, ax = page(
        "三道坎",
        "一道比一道难缠",
        source="来源：行业公开资料 2026；中国粉体网产业化调研。",
        punch="问题不在于能不能改，在于能不能每天都改得一样。",
        foot="说明：电导率为材料本征参数，不同改性工艺差异较大。")

    columns(ax, [
        ("第一道", RED, "导电性",
         "电子电导率约\n10⁻¹³ 西门子/厘米，\n只有铁锂的十分之一。\n\n锂离子扩散速率\n只有铁锂的万分之一。\n\n碳包覆能救，\n但碳层厚度两头难。",
         "难点", "窗口太窄，\n批次一致性\n难控。"),
        ("第二道", NAVY, "锰溶出",
         "充电到高位，\n三价锰引发晶格畸变。\n\n锰离子析出，\n迁移到负极沉积。\n\n破坏 SEI 膜，\n消耗活性锂。",
         "结果", "循环寿命\n不如铁锂。"),
        ("第三道", TEAL, "压实与双平台",
         "颗粒做小以缩短\n扩散路径，\n压实密度只有\n2.3—2.5 克/立方厘米。\n\n放电有两段平台，\nBMS 要重新标定。",
         "代价", "体积能量密度\n被还回去一部分。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图2_三道坎")


def fig3():
    fig, ax = page(
        "十倍差",
        "名义产能与真实产量",
        source="来源：中国粉体网 2026；各公司公告与行业机构预测。",
        punch="瓶颈不在制造，在验证和接受度。",
        foot="说明：2026 年产量为预测值；60 万吨含分期建设与未投产项目。")

    vbars(ax, [
        ("2024\n产量（万吨）", 0.93, GRAY),
        ("2025\n产量（万吨）", 2.85, NAVY),
        ("2026\n产量（万吨）", 7.0, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=8.0, label_size=8.2, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "名义扩产产能超 60 万吨，产能利用率一成出头", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "2025 年 2.85 万吨，同比增超 200%；纯用方案仍在“小批量”门口。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_产量与产能")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
