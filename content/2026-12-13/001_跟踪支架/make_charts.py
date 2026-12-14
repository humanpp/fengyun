# -*- coding: utf-8 -*-
"""《风一大支架就自己放平，七成放平是白放的》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "四个关键数",
        "支架这门生意有多大",
        source="来源：天合跟踪公开演讲；三个皮匠报告 2026；能源电力期刊网。",
        punch="它最贵的不是钢，是该不该躺下的判断。",
        foot="说明：渗透率口径不一，全球与国内不可直接比较。")

    kpi_row(ax, [
        ("全球渗透率", "约 47%", "优势国家 80% 以上", NAVY),
        ("国内渗透率", "7—8%", "看静态投资，不看发电量", SLATE),
        ("材料里钢材占比", "超 60%", "直接材料占总成本 85%", RED),
        ("可救回的放平", "约 70%", "工程案例结果", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "成本拆开看，只有钢材说话", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("钢材", "占直接材料成本六成以上。钢价一动，全行业利润跟着动。"),
        ("减速装置", "12.1%，让支架转得动的那套齿轮。"),
        ("电控箱", "9.9%，决定它什么时候停。"),
        ("镀锌", "7.4%，管二十年不生锈。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个关键数")


def fig2():
    fig, ax = page(
        "七成白放，怎么来的",
        "三个办法把无谓的保护减下来",
        source="来源：能源电力期刊网《Ⅲ类太阳能资源区平单轴跟踪支架应用》。",
        punch="能用小动作解决的，不做大动作。",
        foot="说明：结果为特定资源区工程案例，其他风况差异较大。")

    columns(ax, [
        ("办法一", NAVY, "延时确认",
         "风速过阈值\n不立刻动。\n\n先看它能不能\n持续：阵风过一下\n就走，不值得动。",
         "省下的是", "那些本来\n十分钟就过去的\n一阵风。"),
        ("办法二", RED, "分级保护",
         "不是只有「放平」\n和「跟踪」两档。\n\n风小一点先转\n到小角度，\n更大才放平。",
         "逻辑", "能用小动作\n解决的，\n不做大动作。"),
        ("办法三", TEAL, "分区系数",
         "全站上百排支架，\n位置与遮挡与\n地形都不同。\n\n各用各的参数，\n而不是全站一套。",
         "结果", "三件合起来，\n少放平约 70%。"),
    ], y=0.190, h=0.500, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_白放的三条路")


def fig3():
    fig, ax = page(
        "两个互相打架的要求",
        "越刚越不容易坏，也越重越贵",
        source="来源：QYR 报告 2026-11-11。",
        punch="在「轻」和「稳」之间找那个点，才是真正的技术活。",
        foot="说明：25 米每秒为极端暴风工况设计口径。")

    hbars(ax, [
        ("全年角度误差上限", 0.5, NAVY),
        ("动态冲击载荷上限", 85, RED),
        ("新项目要求智能算法占比", 68, TEAL),
    ], x_right=0.780, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}", label_size=8.6, value_size=9.4, scale=85.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "单位不一样，但约束是一起的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("±0.5 度", "全年跟踪角度误差，十几米长的板子末端只差几厘米。"),
        ("85%", "大风时动态冲击载荷不得超过设计阈值的 85%。"),
        ("68%", "2026 上半年新开标地面项目要求配 AI 预判算法。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_两个打架的要求")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
