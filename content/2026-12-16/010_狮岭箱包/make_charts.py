# -*- coding: utf-8 -*-
"""《72 小时出样、7 天出货，狮岭一个包有 50 种材料》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "一个镇的速度",
        "72 小时出样，7 天出货",
        source="来源：央视财经 2026-09-13；广州花都发布 2026。",
        punch="不是一家企业快，是整条链随时待命。",
        foot="说明：数据为狮岭镇产业带公开口径。")

    kpi_row(ax, [
        ("企业 + 个体户", "1.3 万 + 6.3 万", "配套网络", NAVY),
        ("年产箱包", "超 7 亿只", "皮具之都", RED),
        ("原辅料", "200 多万种", "几公里内配齐", SLATE),
        ("产业工人", "30—40 万人", "含设计师与版师", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "快是怎么来的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("材料", "一个包有 20—50 种材料，面料、五金、拉链就在附近。"),
        ("版房", "大量专业设计师与打版师傅，改版当天动手。"),
        ("出样", "平均每天出 12—15 个样包，48—72 小时给客人确认。"),
        ("结果", "年新开发设计皮具箱包超 100 万款。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_72小时出样")


def fig2():
    fig, ax = page(
        "小单快返",
        "先小批量试销，卖得好才追单",
        source="来源：央视财经 2026；21 经济网 2026。",
        punch="客户买的不是包，是「上新速度」。",
        foot="说明：出口额为花都区 1—9 月海关口径。")

    vbars(ax, [
        ("花都箱包出口\n（亿元）", 73.3, NAVY),
        ("出口同比\n（%）", 20.9, RED),
        ("运动包客单价\n（美元）", 15.0, TEAL),
    ], x0=0.080, base_y=0.385, max_h=0.275, width=0.100, gap=0.070,
        scale=80.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "第三行为运动包客单价，单位不同仅作同图对照", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "1—9 月出口 73.3 亿元，+20.9%；中东客商一次可挑 60—80 款、下单 6 万—7 万件。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_小单快返")


def fig3():
    fig, ax = page(
        "产业带的升级",
        "从卖产品，到卖确定性",
        source="来源：广交会现场报道 2026；央视财经。",
        punch="合规前置，让小厂做不了、大厂做得成。",
        foot="说明：为 2026 年广交会参展企业做法，非全行业统计。")

    columns(ax, [
        ("过去", GRAY, "拼单价",
         "客户比价，\n一只包差几毛钱\n就能换供应商。\n\n大单囤货，\n款式单一。\n\n认证事后补，\n拖长成交。",
         "模式", "产品竞争。"),
        ("现在", NAVY, "72 小时出样",
         "小单快返，\n先试销再追单。\n\n200 万种材料\n几公里配齐。\n\n功能化：防水、\n手提双肩两用。",
         "模式", "速度竞争。"),
        ("下一步", RED, "合规前置",
         "事前研究法规、\n把认证做完。\n\n展会现场\n直接签约出货。\n\n欧盟、美国\n各有准入门槛。",
         "要求", "体系能力，\n不是人情能力。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_产业带的升级")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
