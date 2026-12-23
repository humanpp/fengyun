# -*- coding: utf-8 -*-
"""《全球七成打印耗材珠海造，但通用耗材在亏钱》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "一小时产业圈",
        "珠海的全球份额",
        source="来源：21 世纪经济报道 2026-11-04；珠海特区报 2026-09-03。",
        punch="一座城市，一个品类，做到世界的标配。",
        foot="说明：市占率为行业协会口径，不同统计范围存在差异。")

    kpi_row(ax, [
        ("全球打印耗材", "70%", "市场份额", RED),
        ("色带", "80%", "兼容墨盒 68%—70%", NAVY),
        ("通用硒鼓", "40%", "远销 150 多国", SLATE),
        ("专利", "7000+ 项", "占全国 80% 以上", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "产业底子", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("企业", "约 700 家，从业人员超 6 万人。"),
        ("产值", "工业总产值超 355 亿元。"),
        ("配套", "一小时产业圈内，约 70% 的零部件可配齐。"),
        ("起源", "1988 年，中国第一条打印色带在珠海诞生。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_一小时产业圈")


def fig2():
    fig, ax = page(
        "通用耗材困境",
        "原厂加密，兼容破解",
        source="来源：公司公开数据 2026；行业报道。",
        punch="你赚的钱，取决于对手更新固件的速度。",
        foot="说明：为目标企业通用耗材业务口径，非全公司。")

    vbars(ax, [
        ("通用耗材营收\n（亿元）", 51.64, NAVY),
        ("同比增速\n（%）", -6.87, RED),
        ("A3 销量\n同比（%）", 125.0, TEAL),
    ], x0=0.080, base_y=0.385, max_h=0.275, width=0.100, gap=0.070,
        scale=130.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "通用耗材：营收 51.64 亿元，净利润为负", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "原厂靠芯片加密与固件升级建壁垒；兼容厂承担逆向适配的研发与法律风险。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_通用耗材的困境")


def fig3():
    fig, ax = page(
        "从耗材到整机",
        "A3 的门槛，走了 15 年",
        source="来源：珠海特区报 2026-09-03；行业数据。",
        punch="国产 A3 已从可用迈向好用，但市场还很小。",
        foot="说明：A3 市占率为 2025 年销量口径。")

    columns(ax, [
        ("门槛", RED, "几十万项专利",
         "A3 零部件比\nA4 多一两千个。\n\n一台复合机\n数千个精密零件。\n\n核心部件自研\n不对外销售，\n关键材料\n签独家协议。",
         "时间", "从 0 到 1\n走了 15 年。"),
        ("市场", NAVY, "国产只占 7%",
         "2025 年中国\nA3 复印机销量\n约 53 万台。\n\n国产品牌\n占比仅 7% 左右。\n\n外资仍占\n主要份额。",
         "含义", "从 1 到 10\n刚开始。"),
        ("新方向", TEAL, "UV 打印",
         "2026 年全球\nUV 打印机约\n16 亿美元。\n\n复合增速 16.5%，\n远高于办公设备。\n\n中国优势在\n墨水与集成。",
         "逻辑", "绕开喷头，\n做配方。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_从耗材到整机")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
