# -*- coding: utf-8 -*-
"""《天然气五块一方，佛山一半的瓷砖窑不敢点火》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个关键数",
        "一个产区在重新算账",
        source="来源：中国建筑卫生陶瓷协会、三个皮匠报告、中国陶瓷网 2026。",
        punch="产量不到五十亿平方米，产能一百二十亿。",
        foot="说明：开窑率为行业调研口径，各月与各产区波动很大。")

    kpi_row(ax, [
        ("全国产量", "48.6 亿㎡", "同比 -17.8%，回到 2007 年前", RED),
        ("全国产能", "超 120 亿㎡", "一半以上注定了不会再开", SLATE),
        ("亏损面", "26.71%", "250 户企业亏损", NAVY),
        ("广东开窑率", "一度 30%", "全国平均约 50%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "十年，产量腰斩", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("2016 年", "峰值 102.6 亿平方米。"),
        ("2024 年", "59.1 亿平方米。"),
        ("2025 年", "48.6 亿平方米，跌 17.8%，回到 2007 年之前。"),
        ("2026 年", "业内预判继续两位数下跌。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个关键数")


def fig2():
    fig, ax = page(
        "三头挤压",
        "气价、退税、辅料，一起上来",
        source="来源：三个皮匠报告 2026；中国陶瓷网 2026。",
        punch="三件事没有一件能自己消化。",
        foot="说明：气价为阶段性水平，随季节与合同浮动。")

    vbars(ax, [
        ("广东气价\n（元/立方米）", 5.0, RED),
        ("其他产区\n（元/立方米）", 2.5, NAVY),
    ], x0=0.150, base_y=0.385, max_h=0.275, width=0.150, gap=0.120,
        scale=5.5, label_size=8.2, value_size=13.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "燃料占成本约三成，广东是烧煤产区的 2.5 倍", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "出口退税 4 月起取消：每出口 1 美元少赚约 9%。釉料墨水涨超 30%，纸箱涨超 30%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三头挤压")


def fig3():
    fig, ax = page(
        "一边关，一边开",
        "不是减产，是换血",
        source="来源：中陶网 2026；中国陶瓷网 2026。",
        punch="过剩的那部分，正在从「老线」变成「没人要的老线」。",
        foot="说明：新窑为低能耗与智能化产线，老线为运转十年以上高能耗产线。")

    columns(ax, [
        ("在关", RED, "29 家破产",
         "2026 上半年全国\n29 家陶企进入\n破产程序。\n\n其中广东 14 家。\n\n拍卖平台上\n建陶资产密集出清。",
         "结果", "有集团以 3 亿元\n接盘整厂资产。"),
        ("在开", TEAL, "超 40 条新窑",
         "上半年全行业\n点火投产的新窑炉\n超过 40 条。\n\n覆盖广东、江西、\n福建等十多个产区。",
         "性质", "优质产能置换\n落后产能，\n不是扩张。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.440)

    save(fig, "图3_一边关一边开")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
