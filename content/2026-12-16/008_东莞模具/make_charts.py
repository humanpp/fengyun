# -*- coding: utf-8 -*-
"""《一副模具报价差五万，差的全在看不了的地方》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "产业版图",
        "珠三角占四成一，东莞镇镇分工",
        source="来源：三个皮匠报告 2026；行业公开资料。",
        punch="一镇做一类，是中国制造业集群的经典样子。",
        foot="说明：集群产值占比为四大集群合计口径。")

    kpi_row(ax, [
        ("珠三角", "41%", "注塑、冲压、压铸闭环", NAVY),
        ("长三角", "32%", "标准化大批量交付", SLATE),
        ("环渤海", "15%", "汽车覆盖件、压铸", TEAL),
        ("东莞四大镇", "各有分工", "长安、横沥、塘厦、虎门", RED),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "东莞的镇域分工", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("长安", "电子件喂出来的冲压级进模、连接器模：十套端子模，七套在这。"),
        ("横沥", "注塑大模：汽车内外饰、保险杠、仪表台；行车要能吊几十吨。"),
        ("塘厦清溪", "靠近电子厂，消费电子件为主。"),
        ("虎门厚街", "中小件和日用品模具。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.185, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_产业版图")


def fig2():
    fig, ax = page(
        "七成在低端",
        "利润率低于 5% 的行业",
        source="来源：三个皮匠报告 2026。",
        punch="不是夕阳，是低端挤爆、高端缺人。",
        foot="说明：利润率口径为低端企业估计，头部企业更高。")

    vbars(ax, [
        ("低端企业\n占比", 70.0, GRAY),
        ("低端企业\n利润率", 5.0, RED),
        ("头部研发\n强度", 5.8, NAVY),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=80.0, label_size=8.0, value_size=11.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "报价差 4.8 万：材料、试模、设计冲速", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "某 12 工位端子级进模：外地 16.8 万，长安 21.6 万；客户最后选了贵的。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_七成在低端")


def fig3():
    fig, ax = page(
        "技术升级的方向",
        "从做形状，到控性能",
        source="来源：三个皮匠报告 2026。",
        punch="低端只要机床，高端要 know-how。",
        foot="说明：数值为行业公开口径，不同项目差异较大。")

    columns(ax, [
        ("精度", RED, "±0.005 毫米",
         "高端微米级精度\n已成主流\n准入标准。\n\n行业平均模具精度\n落在\n±0.01 毫米。\n\n能稳定做到的\n是少数。",
         "门槛", "工艺积累，\n不是设备。"),
        ("效率", NAVY, "45 天 → 18 天",
         "新能源模具\n试模周期。\n\nAI 与数字孪生\n先在数字空间\n模拟变形。\n\n3D 打印随形水路\n冷却时间 −40%，\n变形率 −60%。",
         "变化", "模具从工具\n变成系统。"),
        ("订单", TEAL, "又碎又急",
         "单子比去年\n少了三成，\n但小批量、\n急单反而多。\n\n一礼拜\n赶两三套试模。",
         "应对", "首模阶段拼快，\n量产阶段拼稳。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_技术升级的方向")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
