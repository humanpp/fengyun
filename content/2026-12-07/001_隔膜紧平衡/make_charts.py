# -*- coding: utf-8 -*-
"""《湿法隔膜开工率超 90%，扩产还要等一年》配套图表

事实口径：
  · 2025 年隔膜行业平均产能利用率 75%，湿法超 80%，干法不到五成。
  · 2026 年初湿法达 90% 以上；出货 328.5 亿平米，同比 +44.4%。
  · 扩产周期 1—1.5 年，缺口预期延续至 2027 年。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "开工率已经到顶",
        "隔膜产能利用率（%）",
        source="来源：ICC 鑫椤锂电；EVTank 2026。",
        punch="90% 的开工率，不是繁荣，是短缺的前兆。",
        foot="说明：干法隔膜不到五成，未列入图中。")

    hbars(ax, [
        ("行业平均（2025）", 75, GRAY),
        ("湿法（2025）", 82, NAVY),
        ("湿法（2026 年初）", 90, RED),
    ], x_right=0.780, y_top=0.740, step=0.100, bar_h=0.060,
        value_fmt="{}%", label_size=8.6, value_size=10.0, scale=90)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "三个数字，说明紧在哪", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("干法隔膜", "开工不到五成，和湿法是两个世界。"),
        ("出货量", "328.5 亿平米，同比 +44.4%。"),
        ("扩产周期", "设备到出膜 1—1.5 年，缺口延续到 2027 年。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_开工率")


def fig2():
    fig, ax = page(
        "缺口是怎么来的",
        "需求两头拉，供给一年半才到",
        source="来源：摩根大通调研；起点研究院 2026Q1。",
        punch="薄到 5 微米，才是真正紧的规格。",
        foot="说明：扩产周期为行业通行口径，具体项目有差异。")

    flow(ax, [
        ("两头拉货", "动力要薄\n储能要便宜", RED),
        ("湿法满产", "开工 90% 以上\n二线也满了", NAVY),
        ("扩产要等", "设备交付\n加调试 1—1.5 年", SLATE),
        ("缺口延续", "排队到\n2027 年", TEAL),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "5 微米隔膜难在哪", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("厚度公差", "要控制在零点几微米，局部过薄就报废。"),
        ("穿刺强度", "薄了容易被击穿，安全风险直接上升。"),
        ("涂覆工艺", "陶瓷层要均匀，不能堵孔。"),
        ("分切卷绕", "抗拉强度低，张力控制不好就断带。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.172, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_缺口怎么来的")


def fig3():
    fig, ax = page(
        "扩产都在往高端加",
        "三家企业的规划产能与投资",
        source="来源：上市公司公告，经我的钢铁网 2026-12 汇总。",
        punch="这轮扩产是往高端加，不是往低端堆。",
        foot="说明：规划产能，实际投产时间可能推迟。")

    columns(ax, [
        ("恩捷股份", NAVY, "50 亿平米",
         "· 投资约 40 亿元\n"
         "· 扩隔膜产能\n"
         "· 前三季净利 15.4—20.5 亿\n"
         "· 同比扭亏为盈\n"
         "· 开工高位运行",
         "看点", "从亏到盈\n价格企稳\n销量显著增长"),
        ("璞泰来", RED, "72 亿平米",
         "· 计划投资 56 亿元\n"
         "· 隔膜扩产\n"
         "· 负极与隔膜双线\n"
         "· 客户绑定深\n"
         "· 扩产按需推进",
         "看点", "打的是\n一体化配套\n不是单卖膜"),
        ("佛塑科技", TEAL, "80 亿平米",
         "· 两个项目约 71.58 亿\n"
         "· 韶关 40 亿湿法\n"
         "· 武安 40 亿涂覆\n"
         "· 拟定增募资 40 亿\n"
         "· 新进入者",
         "看点", "钱到位了\n关键看\n认证与良率"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三家扩产")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
