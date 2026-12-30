# -*- coding: utf-8 -*-
"""《10千伏直接变800伏，一台固态变压器贵3到5倍》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "固态变压器：一步到位，但贵得多",
        source="来源：中国联通中讯院（2026-09-28）、彭博新能源财经（2026-12-01）、百度百科。",
        punch="10 千伏交流，一步变成 800 伏直流。",
        foot="说明：成本为本体口径，不含土建与配电改造。")

    kpi_row(ax, [
        ("固态变压器成本", "3—5 倍", "约为传统方案", RED),
        ("转换效率", "98.2%", "较传统方案 +2—3 个百分点", NAVY),
        ("输入 → 输出", "10 千伏 → 800 伏", "一步式变换", SLATE),
        ("实际运行项目", "很少", "主流厂商都已发布样机", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "电从电网到芯片，少走几道弯", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("老路", "10 千伏交流 → 工频变压器 → 低压交流 → 多级整流 → 50 伏直流"),
        ("新路", "10 千伏交流 → 碳化硅高频 → 高频变压器 → 800 伏直流"),
        ("省在哪", "少掉工频变压器与多级交直流转换，效率提升 2—3 个百分点"),
        ("卡在哪", "成本 3—5 倍、标准缺失、真正运行的项目少"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.152, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "电费账",
        "一座 10 兆瓦机房一年的电力损耗（万度）",
        source="来源：中国联通中讯院（2026-09-28）；本文按年运行 8,760 小时估算。",
        punch="效率差 2 个多点，一年少损耗约 190 万度电。",
        foot="说明：以年用电 8,760 万度为基数，按效率差折算损耗，不含制冷与其他损耗。")

    vbars(ax, [
        ("传统方案损耗\n（按效率 96%）", 350, RED),
        ("固态变压器损耗\n（效率 98.2%）", 158, TEAL),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.240, gap=0.200,
        scale=420.0, label_size=8.6, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "一年少损耗约 192 万度，按 0.7 元/度折算约 134 万元电费",
            fontsize=8.4, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "同样的算法，规模放到 100 兆瓦，一年就是约 1,340 万元；还没算少掉的占地与铜材。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_电费账")


def fig3():
    fig, ax = page(
        "三层账",
        "一台固态变压器，钱花在哪三段",
        source="来源：中国联通中讯院、彭博新能源财经、雪球专栏（2026-12-20）。",
        punch="最确定的是上游：碳化硅与高频磁材。",
        foot="说明：为产业链分工描述，不指向具体企业。")

    columns(ax, [
        ("器件", NAVY, "碳化硅",
         "固态变压器用大量\n高压碳化硅功率\n器件做高频开关；\n衬底价格两年跌\n去六到七成，器\n件成本有下降空\n间；高压模块仍\n贵，是成本大头。",
         "降本", "衬底跌价，器件\n才有降价空间。"),
        ("磁与材料", RED, "高频化",
         "工频变压器用铁芯\n铜绕组，便宜；\n高频变压器要纳\n米晶、铁氧体等\n软磁材料，磁芯\n更小、工艺更难；\n发热大，液冷与\n导热材料要跟上。",
         "换道", "从“绕线圈”到\n“做磁芯”。"),
        ("系统", TEAL, "配电重构",
         "机房要从交流配电\n改成 800 伏直流；\n保护、检测、接\n口标准仍在制定；\n华为 12 月表态全\n面推进；样机多、\n实际运行项目少。",
         "验证", "标准与可靠性\n比价格更难。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
