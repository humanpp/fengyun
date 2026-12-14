# -*- coding: utf-8 -*-
"""《同样是储能温控，液冷 35%，风冷只有 15%》配套图表

事实口径：
  · 液冷毛利 28%—35%（头部可破 35%），风冷 15%—22%。
  · 液冷渗透率 2025 年底 78%，2026 年有望破 85%。
  · 2026 年国内储能液冷市场预计 402 亿元。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, vbars, columns)


def fig1():
    fig, ax = page(
        "两条毛利的线",
        "储能温控的四个数",
        source="来源：研报大全《2026 储能温控行业深度拆解》；中研普华测算。",
        punch="毛利差一倍，差在「能不能标准化」。",
        foot="说明：为行业整体口径，不同企业产品与客户结构差异很大。")

    kpi_row(ax, [
        ("液冷毛利率", "28%—35%", "头部可破 35%", RED),
        ("风冷毛利率", "15%—22%", "中小厂净利不足 5%", SLATE),
        ("液冷渗透率", "85%", "2026 年有望突破", NAVY),
        ("国内储能液冷", "402 亿元", "2026 年预计规模", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么液冷非上不可", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("电池怕热", "工作温度每升高 10 摄氏度，老化速度约翻一倍。"),
        ("风冷吃亏", "空气对流换热系数低，大容量高负荷下温差压不住。"),
        ("木桶效应", "整组电池寿命，由最热的那几只有决定。"),
        ("一句话", "在大储场景，液冷不是「更好」，是「只能用它」。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_两条毛利的线")


def fig2():
    fig, ax = page(
        "液冷与风冷的毛利",
        "同一条链，两种价格（毛利率，%）",
        source="来源：研报大全《2026 储能温控行业深度拆解》，券商盈利模型测算。",
        punch="一个卖方案，一个卖整机。",
        foot="说明：取区间上限对照，实际企业随产品结构落在区间内不同位置。")

    vbars(ax, [
        ("液冷", 35.0, RED),
        ("风冷", 22.0, SLATE),
    ], x0=0.160, base_y=0.385, max_h=0.275, width=0.140, gap=0.120,
        scale=35.0, label_size=9.0, value_size=13.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "差的不只是 13 个点，是商业模式", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "液冷按项目做设计，管路、支架、接口都不一样，是人力密集；风冷买件组装卖整机，是产能密集，规模一大就被价格战追上。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_液冷与风冷的毛利")


def fig3():
    fig, ax = page(
        "三层梯队",
        "分界不在技术，在「有没有非标能力」",
        source="来源：研报大全 2026，基于 2026 年中报预告及券商盈利模型。",
        punch="站在「非标」那一侧，毛利越做越高。",
        foot="说明：毛利率与净利率为行业整体口径，企业间差异较大。")

    columns(ax, [
        ("第一梯队", RED, "毛利 30% 以上",
         "净利率约 15%\n做的是方案加设备\n抗风险能力最强\n交付与调试全流程\n跟电池厂协同设计",
         "卖的是解决方案", "份额约 16%\n格局仍在移动"),
        ("第二梯队", NAVY, "毛利 25%—30%",
         "受益于液冷订单放量\n业绩增速高于行业平均\n做的是设备加部分定制\n在细分场景找差异",
         "卖的是定制设备", "增速快\n但护城河浅"),
        ("第三梯队", SLATE, "毛利 20% 以下",
         "做的是标准机\n买件、组装、卖整机\n受价格战冲击明显\n中小厂净利不足 5%",
         "卖的是零件", "行业出清\n加速中"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_三层梯队")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
