# -*- coding: utf-8 -*-
"""《水深过了五十米，一根桩从 1200 吨变成 2500 吨》配套图表

事实口径：
  · 直径 8 米单桩：30 米水深约 70 米长 1200 吨；60 米水深 90 米以上、壁厚 60→90mm、2500 吨。
  · 海风累计装机 5127 万千瓦，占全球一半以上；十五五投资 7000 亿元。
  · 三山岛三离岸 83—90 公里、水深 47—52 米、50 万千瓦。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "水深翻一倍，重量翻一倍",
        "直径 8 米单桩的重量（吨）",
        source="来源：科普中国 2026-12-06。",
        punch="不是桩贵了，是能干这个活的船少了。",
        foot="说明：为直径 8 米单桩的示例值，实际随机组与地质条件变化。")

    hbars(ax, [
        ("60 米水深", 2500, RED),
        ("30 米水深", 1200, NAVY),
    ], x_right=0.800, y_top=0.690, step=0.110, bar_h=0.070,
        value_fmt="{:,.0f}", label_size=9.2, value_size=11.5, scale=2500)

    kpi_row(ax, [
        ("累计装机", "5127 万千瓦", "占全球一半以上", RED),
        ("十五五投资", "7000 亿元", "较十四五翻番", NAVY),
        ("三山岛三离岸", "83—90 公里", "水深 47—52 米", TEAL),
        ("2030 年目标", "1 亿千瓦", "累计装机", SLATE),
    ], x0=0.050, y=0.220, w_each=0.216, h=0.150, gap=0.024)

    save(fig, "图1_桩有多重")


def fig2():
    fig, ax = page(
        "三条路，各有各的代价",
        "漂浮式平台的三类技术路线",
        source="来源：科普中国 2026-12-06；行业公开资料。",
        punch="没有最优解，只有最合适的解。",
        foot="说明：三类路线适配水深与施工资源不同，仍处示范与验证阶段。")

    columns(ax, [
        ("路线一", NAVY, "立柱式",
         "· 像巨大浮标\n"
         "· 重心低、吃水深\n"
         "· 稳定性最好\n"
         "· 适合百米以上水深\n"
         "· 对港口航道要求高",
         "代价", "吃水太深\n浅水港\n出不了港"),
        ("路线二", RED, "半潜式",
         "· 立柱加浮箱\n"
         "· 水线面积大\n"
         "· 稳性较好\n"
         "· 国内样机用得最多\n"
         "· 港口要求低",
         "代价", "钢材用量大\n成本不低\n但工程最成熟"),
        ("路线三", TEAL, "张力腿式",
         "· 垂直张紧索锁住\n"
         "· 垂荡运动极小\n"
         "· 运动性能最好\n"
         "· 锚固载荷大\n"
         "· 安装窗口短",
         "代价", "风浪一大\n就装不了\n窗口极紧"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_三类平台")


def fig3():
    fig, ax = page(
        "往深水走，四样东西一起变",
        "深远海带来的连锁反应",
        source="来源：行业公开资料汇总，2026-12。",
        punch="风机占比在降，基础和施工占比在升。",
        foot="说明：为一般性趋势归纳，不同项目差异较大。")

    flow(ax, [
        ("桩更长更重", "1200 吨\n到 2500 吨", RED),
        ("船要更大", "3500 吨吊\n70 米水深", NAVY),
        ("海缆更长", "单回 122 公里\n500 千伏", SLATE),
        ("运维更难", "母船与驻人\n成本更高", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "7000 亿怎么分", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("风机", "单价在降，但单台容量在涨，总额仍往上。"),
        ("基础与施工", "深远海最贵的一块：桩、平台、系泊、安装船。"),
        ("送出", "离岸越远，海缆越长，这一块占比越高。"),
        ("运维", "母船、直升机、驻人平台，成本远高于近海。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.176, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_深海化四变")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
