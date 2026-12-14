# -*- coding: utf-8 -*-
"""《同样一个合页，304 卖两块二，201 卖六毛》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "一个合页的两段钱",
        "材料段和工序段，可以互相覆盖",
        source="来源：1688 平台挂牌价（2026 年 12 月）、厂商公开参数。",
        punch="加了轴承的 201，比不加轴承的 304 还贵。",
        foot="说明：单价为公开挂牌价，实际成交随批量与规格浮动。")

    kpi_row(ax, [
        ("两寸 201", "0.60 元", "最低档，靠量活着", GRAY),
        ("两寸 304", "2.20 元", "差 3.7 倍", RED),
        ("三寸 304", "3.60 元", "规格每大一档加一截", NAVY),
        ("轴承款 201", "3.49 元", "工序比材料更贵", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "钱花在哪", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("材料段", "钢带、镍、铬——镍占 304 成本的大头。"),
        ("工序段", "冲压、卷圆、振光、装配，每道几毛钱。"),
        ("分界线", "材料涨、工序跌，中间那一档被两头挤掉。"),
        ("关键", "锈是第三年才出现的，价格是第一秒被看见的。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_一个合页两段钱")


def fig2():
    fig, ax = page(
        "两种钢，两个价",
        "差价八成来自那 7 个百分点的镍",
        source="来源：1688 平台挂牌价（2026 年 12 月）；不锈钢成分公开资料。",
        punch="镍不让它更亮、更硬，只让它不生锈。",
        foot="说明：201 以锰、氮替代大部分镍，含镍约 1%；304 含镍约 8%。")

    vbars(ax, [
        ("201 两寸\n（元/只）", 0.60, GRAY),
        ("304 两寸\n（元/只）", 2.20, RED),
        ("316 同规格\n（元/只）", 3.30, NAVY),
    ], x0=0.130, base_y=0.385, max_h=0.275, width=0.130, gap=0.110,
        scale=3.8, label_size=8.2, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "201 撑一到两年，304 撑十年以上（行业经验口径）", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "316 加 2% 钼，抗氯离子再上一档，比 304 高约 50%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_两种钢的钱")


def fig3():
    fig, ax = page(
        "三个档位，三种命",
        "越往上，量越小、价越高、客户越理性",
        source="来源：行业公开报价与应用场景资料（2026）。",
        punch="中间那一档最难受：没有成本优势，也没有不可替代性。",
        foot="说明：档位按材料与应用场景划分，不代表具体企业。")

    columns(ax, [
        ("最低档", GRAY, "201",
         "工地、出租房、\n临时设施。\n\n验收不看三年后。\n\n涨价空间为零，\n客户随时可换。",
         "命运", "永远在等\n下一个\n更便宜的对手。"),
        ("中间档", RED, "304",
         "自住、精装、\n沿海住宅。\n\n客户会犹豫。\n\n往上被 316 压，\n往下被 201 拽。",
         "陷阱", "两头受挤，\n涨价客户就跑。"),
        ("最高档", TEAL, "316",
         "海边、船用、\n泳池边。\n\n量很小，\n但毛利最稳。\n\n客户找不到替代。",
         "护城河", "不是钢，\n是场景与\n检测门槛。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三个档位")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
