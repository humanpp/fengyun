# -*- coding: utf-8 -*-
"""《珠海680家打印耗材厂，出货涨8%单价却跌了19%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "珠海打印耗材：产能很大，单价在跌",
        source="来源：行业研究报告（2026-12）、纳思达 2026 年三季报。",
        punch="出货 +8.48%，收入 -12.19%，单价降约 19%。",
        foot="说明：单价降幅为按收入与出货量增速推算的隐含值。")

    kpi_row(ax, [
        ("珠海企业数", "680 余家", "产值超 500 亿元，约占全国 65%", NAVY),
        ("通用耗材收入", "-12.19%", "2026 年前三季度 34.81 亿元", RED),
        ("出货量", "+8.48%", "隐含单价降约 19%", RED),
        ("极海微收入", "+18.91%", "前三季 9.66 亿元，芯片在涨", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么量增价跌：三个原因", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("大盘", "2026 年中国打印耗材市场约 1,690 亿—1,725 亿元，同比 +2.5%"),
        ("竞争", "珠海 680 家、全国产能集中，通用耗材只能靠价格抢份额"),
        ("结构", "原装耗材毛利约 70%，通用仅 30%—40%，降价空间被两头挤"),
        ("迁移", "价值往芯片（极海 +18.91%）与整机（奔图）走，耗材端利润薄"),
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
        "毛利对比",
        "原装与通用耗材毛利率（%）",
        source="来源：行业研究资料（2026-12）。",
        punch="原装约 70%，通用 30%—40%。",
        foot="说明：为行业估算区间，不同产品、渠道存在差异。")

    vbars(ax, [
        ("原装耗材", 70, NAVY),
        ("通用耗材", 35, RED),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.220, gap=0.160,
        scale=80.0, label_size=8.6, value_size=11.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "原装靠生态守毛利，通用靠价格抢份额：一降一守，差距就拉开了",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "通用耗材毛利率取 30%—40% 的中值 35% 作示意，非精确值。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_毛利对比")


def fig3():
    fig, ax = page(
        "三层账",
        "打印耗材这条链：耗材、芯片、整机",
        source="来源：纳思达财报、行业研究报告（2026-12）。",
        punch="珠海卖的是产能，赚的是芯片与整机的差价。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("耗材", NAVY, "单价年降 19%",
         "珠海 680 家；\n通用耗材\n收入 34.81 亿、\n同比 -12.19%；\n出货 +8.48%；\n净利 0.53 亿\n扭亏；\n色带全球 90%、\n墨盒 70%。",
         "状态", "量增价跌"),
        ("芯片", RED, "极海 +18.91%",
         "极海微前三季\n收入 9.66 亿、\n同比 +18.91%；\n出货 5.42 亿颗\n+21.28%；\n通用耗材芯片\nCR3 61.8%、\n纳思达 41.5%；\n主控芯片过\n安可测评。",
         "状态", "利润在这里"),
        ("整机", TEAL, "奔图 2,000 万台",
         "奔图累计出货\n超 2,000 万台、\n全球激光打印机\n出货第四；\n营收约 6 亿多\n美元，占全球\n近千亿美元\n打印机产值\n约 1%。",
         "状态", "量有、价低"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
