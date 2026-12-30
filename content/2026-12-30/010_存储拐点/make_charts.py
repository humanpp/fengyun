# -*- coding: utf-8 -*-
"""《存储连涨7个季度，机构说闪存一季度要跌8%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "存储 2027 年一季度：涨势收窄、闪存转跌",
        source="来源：集邦咨询（2026-12-29）、上海证券报（2026-12-29）。",
        punch="内存涨 3%—8%，闪存跌 3%—8%。",
        foot="说明：合约价为机构预测；现货价为公开市场报价。")

    kpi_row(ax, [
        ("2027Q1 常规 DRAM", "+3%—8%", "四季度为 +10%—15%", NAVY),
        ("2027Q1 NAND", "-3%—-8%", "四季度为 +8%—13%", RED),
        ("16Gb DDR5 现货", "50.17 美元", "10 月底为 61.50 美元", SLATE),
        ("企业级 SSD", "持平", "唯一有望稳住的价格", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么闪存先跌：三件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("需求", "PC、手机砍单降配，闪存用量跟着减"),
        ("渠道", "现货商先抛货，12 月 NAND 晶圆两周跌约 27%"),
        ("供给", "原厂制程升级提效率，供给弹性比内存大"),
        ("支撑", "DRAM 有 HBM、服务器和长约托着，只是涨得慢"),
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
        "涨幅收窄",
        "合约价环比涨幅：四季度 vs 2027 年一季度（%）",
        source="来源：集邦咨询（2026-12-29）。",
        punch="DRAM 从 12.5% 降到 5.5%（中值），NAND 转跌。",
        foot="说明：取预测区间中值；NAND 一季度为 -5.5%，图中未画负值。")

    vbars(ax, [
        ("DRAM\n2026Q4", 12.5, NAVY),
        ("DRAM\n2027Q1", 5.5, TEAL),
        ("NAND\n2026Q4", 10.5, SLATE),
    ], x0=0.060, base_y=0.385, max_h=0.275, width=0.180, gap=0.120,
        scale=20.0, label_size=7.4, value_size=10.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "NAND 2027Q1 转为 -3%—-8%；含 HBM 的整体 DRAM 涨 10%—15%",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "内存只是「涨得慢了」，闪存才是「真跌」；两者不能混为一谈。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_涨幅")


def fig3():
    fig, ax = page(
        "三层账",
        "存储这条链：原厂、模组厂、终端",
        source="来源：公开报道（2026-12）。",
        punch="上游锁长约，中游背库存，终端先砍单。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("原厂", NAVY, "锁长约",
         "三星、海力士、\n美光；\nHBM 吃掉\n晶圆产能；\n服务器内存\n继续倾斜；\n长约 LTA\n锁量锁价；\n消费级颗粒\n排产靠后。",
         "卡点", "产能分配"),
        ("模组厂", RED, "背库存",
         "成本按合约\n重定、售价\n跟现货走；\n合约涨现货\n跌时价差\n被挤；\n高位囤货\n要计提；\n中小模组厂\n最难受。",
         "卡点", "两头受挤"),
        ("终端", TEAL, "砍单降配",
         "PC、手机降配\n砍单；\n12 月华强北\nDDR4 16G\n跌到 560—\n590 元；\nIDC：2027 年\n手机是\n「磨底年」。",
         "结果", "需求走弱"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
