# -*- coding: utf-8 -*-
"""《锂精矿不许出口了，全球第四大产锂国只剩一家厂》配套图表

事实口径：
  · 2027 年津巴布韦矿端产量约 24 万吨 LCE（七禾网 2026-12）。
  · 现有硫酸锂产能仅华友 Arcadia 3 万吨 LCE。
  · 悲观情形对华供给 12—15 万吨、乐观（配额制）约 25 万吨（Mysteel 2026-11-30）。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "24 万吨的矿，3 万吨的厂",
        "津巴布韦锂资源：产量、加工能力与对华供给（万吨 LCE）",
        source="来源：七禾网 2026-12；上海钢联 2026-11-30 解读。",
        punch="24 万吨的矿，只有 3 万吨的加工能力。",
        foot="说明：对华供给为机构情形假设，非实际发运量。")

    hbars(ax, [
        ("2027 年矿端产量", 24, NAVY),
        ("现有硫酸锂产能", 3, RED),
        ("悲观情形对华供给", 13, SLATE),
        ("乐观情形对华供给", 25, TEAL),
    ], x_right=0.780, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{} 万吨", label_size=8.4, value_size=9.4, scale=25)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "为什么缺口这么大", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("只认硫酸锂", "精矿与未加工矿一律不许出口。"),
        ("一家在产", "其余主力矿山本地加工厂 2027 年二季度后才投。"),
        ("库存缓冲", "港口库存可撑一季度，压力落在二三季度。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.166, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_24万吨的矿")


def fig2():
    fig, ax = page(
        "卡在第二环",
        "从矿山到电池，禁令只掐住了中间那一段",
        source="来源：财联社 2026-10-09；七禾网 2026-12。",
        punch="它卡的不是矿山，是矿山到冶炼厂的那段路。",
        foot="说明：链条为简化示意，实际还有贸易与发运环节。")

    flow(ax, [
        ("原矿", "2022 年起\n已限制出口", GRAY),
        ("锂精矿", "2027 年 1 月\n起禁止出口", RED),
        ("硫酸锂", "唯一被允许\n出口的形态", NAVY),
        ("碳酸锂", "进正极\n进电芯", TEAL),
    ], y=0.605, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "三步走的时间表", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("2025 年 6 月", "宣布自 2027 年 1 月起禁止锂精矿出口。"),
        ("2026 年 2 月", "以打击违规出口为由，立即暂停精矿出口。"),
        ("2026 年 4 月", "配额恢复，条件是书面承诺建硫酸锂厂。"),
        ("2026 年 10 月", "政府表态：不延期，1 月 1 日照常执行。"),
        ("2026 年 11 月", "改出口计税口径，未确认禁令是否如期。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.6, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.032

    save(fig, "图2_禁令卡在哪")


def fig3():
    fig, ax = page(
        "三方各算各的账",
        "同一批矿，三种诉求",
        source="来源：财联社 2026-10-09；上海钢联 2026-11-30；我的钢铁网 2026-12-03。",
        punch="资源国要附加值，矿山要现金流，锂盐厂要料。",
        foot="说明：三方立场为公开表态与行业调研的归纳。")

    columns(ax, [
        ("政府", RED, "要附加值",
         "· 不卖原矿\n"
         "· 不卖精矿\n"
         "· 只卖硫酸锂\n"
         "· 就业留在本地\n"
         "· 配额说了算",
         "态度", "明确不延期\n先看批不批\n再看批多少"),
        ("矿山", NAVY, "要现金流",
         "· 硫酸锂厂在建\n"
         "· 停产就是断供\n"
         "· 库存压力已现\n"
         "· 申请延期被拒\n"
         "· 只能等配额",
         "处境", "矿在山上\n钱在港口\n账在银行"),
        ("中国锂盐厂", TEAL, "要料",
         "· 12 月起备库\n"
         "· 矿端基差走强\n"
         "· 港口库存下降\n"
         "· 产量环比 -11.2%\n"
         "· 先保一季度",
         "动作", "先锁料\n再谈价\n最后才谈量"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三方账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
