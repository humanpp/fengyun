# -*- coding: utf-8 -*-
"""《全国每三台智能坐便器一台潮州造，出口113.95亿元》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "潮州陶瓷与智能卫浴：产值、出口、占比",
        source="来源：南方财经／潮州发布（2026-12-26）。",
        punch="每三台智能坐便器，就有一台潮州造。",
        foot="说明：数据为 2025 年潮州陶瓷产业口径。")

    kpi_row(ax, [
        ("潮州陶瓷产值", "700 亿元", "2025 年工业总产值约", RED),
        ("陶瓷出口额", "113.95 亿元", "2025 年，连续两年新高", NAVY),
        ("出口占全市", "48.4%", "占潮州出口总额近一半", SLATE),
        ("智能坐便器", "每 3 台 1 台", "全国每三台有一台潮州造", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "一个产区的底气与隐忧", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("出口", "2025 年出口 113.95 亿元，占全市出口总额 48.4%，销往 160 多个国家和地区"),
        ("智造", "自动化设备超 5,000 台套、智能化设备 300 台套，数字化覆盖率超 50%"),
        ("质量", "电子坐便器 3C 认证；全国首个产区级质量追溯平台；合格率 99.5% 以上"),
        ("结构", "潮安智能卫浴企业约 320 家，其中规上 75 家；四大产业大会累计近百亿元意向订单"),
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
        "320 与 75",
        "潮安智能卫浴企业：总数、规上与其余（家）",
        source="来源：汕头电视台／潮州发布（2026-12-24）。",
        punch="320 家里，规上只有 75 家。",
        foot="说明：其余 245 家为总数减规上之数。")

    vbars(ax, [
        ("企业总数", 320, NAVY),
        ("规上企业", 75, RED),
        ("其余企业", 245, SLATE),
    ], x0=0.150, base_y=0.385, max_h=0.275, width=0.210, gap=0.130,
        scale=320.0, label_size=8.6, value_size=11.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "潮安智能卫浴企业约 320 家，其中规上 75 家，占比约 23.4%",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "「全国每三台一台」说的是产区；剩下 245 家，多在给整机厂做配套与代工。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_320与75")


def fig3():
    fig, ax = page(
        "三层账",
        "潮州卫浴：产业基础、智造、集群",
        source="来源：南方财经／潮州发布（2026-12-26）、汕头电视台（2026-12-24）。",
        punch="产量是一回事，一台能赚多少是另一回事。",
        foot="说明：为产区结构梳理，不指向具体买卖判断。")

    columns(ax, [
        ("产业基础", NAVY, "113.95 亿元",
         "2025 年陶瓷\n产业产值约\n700 亿元；\n出口 113.95\n亿元，占全市\n出口 48.4%；\n出口连续两年\n新高；产品销\n往 160 多个\n国家和地区。",
         "出口近半", "一业独大"),
        ("智造", RED, "50%+",
         "陶瓷企业数字\n化覆盖率超\n50%；自动化\n设备超 5,000\n台套、智能化\n设备 300 台套；\n合格率 99.5%\n以上；3C\n认证、追溯\n平台、湾区\n认证。",
         "数字化 50%", "从便宜到可信"),
        ("集群", TEAL, "320 → 75",
         "潮安智能卫浴\n企业约 320\n家，规上 75\n家；2026 年\n入选国家级\n中小企业特色\n产业集群；\n四届产业大会\n累计近百亿元\n意向订单。",
         "320→75", "小厂做配套"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
