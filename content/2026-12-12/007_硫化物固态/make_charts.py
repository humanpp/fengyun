# -*- coding: utf-8 -*-
"""《固态电池卡在怕水》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "四个关键数",
        "固态电池贵在哪",
        source="来源：三个皮匠报告《全固态电池研发进展》2026；科普中国网 2026。",
        punch="贵的不是配方，是那套不含水汽的空气。",
        foot="说明：设备投资倍数存在不同口径，此处取整线含厂房口径。")

    kpi_row(ax, [
        ("电芯成本", "1.6—2.2", "元/瓦时；铁锂 0.39—0.5", RED),
        ("设备投资", "15—18 亿", "元/吉瓦时", NAVY),
        ("对比液态线", "8—12 倍", "现有产线 90% 不可复用", SLATE),
        ("中试线良率", "60—70%", "液态线超过 94%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "干燥房到底有多干", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("常规锂电", "车间露点通常零下 20 度上下。"),
        ("硫化物线", "露点须低于零下 40 度，部分工序到零下 60 至 70 度。"),
        ("代价", "能耗为普通产线数倍，除湿与空调投资占比很高。"),
        ("原因", "遇水生成硫化氢：有毒、臭鸡蛋味、腐蚀铜和镍。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个关键数")


def fig2():
    fig, ax = page(
        "三道关，一道比一道硬",
        "界面 / 枝晶 / 制造",
        source="来源：盐城市科技创新综合服务平台 2026；科普中国网 2026。",
        punch="水可以用钱解决，界面不行。",
        foot="说明：界面阻抗为全固态样品与液态体系的对照。")

    columns(ax, [
        ("第一关", NAVY, "界面",
         "固体与固体\n只能靠加压贴合。\n\n留下 1.2% 的孔隙，\n锂离子就得绕路。",
         "阻抗", "液态数欧姆 / 平方厘米，\n全固态常数十欧姆。"),
        ("第二关", RED, "锂枝晶",
         "硫化物偏软，\n锂仍沿晶界\n和微孔洞析出。\n\n冷压片孔隙率\n25%—28%。",
         "压力", "实验室 20 兆帕，\n量产多为 5 兆帕。"),
        ("第三关", TEAL, "制造",
         "遇水出硫化氢，\n整线要干燥房。\n\n物料走过渡舱，\n人员加密闭防护。",
         "结果", "90% 液态产线\n无法复用。"),
    ], y=0.205, h=0.490, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_三道关")


def fig3():
    fig, ax = page(
        "成本与良率，两道窄门",
        "而且互相咬合",
        source="来源：三个皮匠报告 2026，硫化锂价格为 2026 年 9 月均价。",
        punch="良率低推高成本，成本高限制需求，需求不足又卡住良率。",
        foot="说明：硫化锂价格与产能为公开统计口径。")

    hbars(ax, [
        ("企业目标价（万元/吨）", 50, TEAL),
        ("2026 年 9 月均价（万元/吨）", 130, RED),
        ("2026 年初均价（万元/吨）", 200, NAVY),
    ], x_right=0.760, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}", label_size=8.6, value_size=9.4, scale=200.0)

    card(ax, 0.045, 0.205, 0.900, 0.215, LIGHT, face=PALE)
    ax.text(0.068, 0.398, "命门在一种原料上", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.380, 0.380], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("占比", "硫化锂在硫化物固态电解质成本里占 70%—80%。"),
        ("产能", "全球 2026 年有效产能约 830 吨。"),
        ("价格", "2026 年 9 月约 130 万元/吨，年初为 200 万元/吨。"),
        ("结论", "规划可以写得很大，产能要一吨一吨长出来。"),
    ]
    y = 0.350
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_成本与良率")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
