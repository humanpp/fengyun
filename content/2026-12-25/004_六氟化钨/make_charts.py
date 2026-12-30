# -*- coding: utf-8 -*-
"""《一块高带宽内存要填一层钨，六氟化钨一年涨2.5倍》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "六氟化钨：存储堆叠背后的气体",
        source="来源：51 化工网、氟化工产业链周报、我的钢铁网（2026-12）。",
        punch="一块 HBM 里，钨靠这口气填进去。",
        foot="说明：价格区分 5N / 6N / 7N 纯度口径，报价差异较大。")

    kpi_row(ax, [
        ("5N 六氟化钨", "1,810 元/kg", "去年同期 523 元", RED),
        ("全球缺口", "约 2,000 吨", "日本两家永久停产，占约 25%", NAVY),
        ("全球需求", "近 9,000 吨", "2025 年，五年复合增速约 14%", SLATE),
        ("6N 级报价", "220—300 万元", "7N 长协超 330 万元/吨", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么一种气体能这么紧", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("用途", "化学气相沉积填钨：HBM 的硅通孔、3D NAND 的字线都靠它"),
        ("供给", "2026 年 7 月两家日本企业永久停产，占全球约 25% 产能"),
        ("需求", "单条 HBM 产线年耗 150—300 吨；NAND 堆到 500 层，耗气增约 37 倍"),
        ("替代", "钼只能替换 NAND 字线，TSV 与逻辑接触孔仍用钨，改线成本高"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "缺口账",
        "全球六氟化钨需求（吨/年）",
        source="来源：51 化工网（2026 年）；缺口为行业估算口径。",
        punch="需求五年翻倍，供给一次少了四分之一。",
        foot="说明：需求为行业估算，缺口 2,000 吨为停产产能折算。")

    vbars(ax, [
        ("2020 年", 4500, SLATE),
        ("2025 年", 9000, RED),
    ], x0=0.210, base_y=0.385, max_h=0.275, width=0.240, gap=0.190,
        scale=10000.0, label_size=9.4, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "2026 年 7 月，占全球约 25% 产能的两家日本企业永久停产，缺口约 2,000 吨/年",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "单条 HBM 产线年耗 150—300 吨；3D NAND 层数从 128 层向 500 层走，单片耗气约增 37 倍。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_缺口账")


def fig3():
    fig, ax = page(
        "三层账",
        "气体紧缺，谁受益、谁被卡、谁想替代",
        source="来源：51 化工网、氟化工产业链周报、侨源股份公告（2026-11-06）。",
        punch="缺口最硬的时候，赚钱的是已经在上面的。",
        foot="说明：为产业链分工描述，不指向具体企业。")

    columns(ax, [
        ("气体厂", NAVY, "最赚钱",
         "中船特气 2,000 吨\n/年、全球第一，\n全系 6N 级；三季\n度净利同比\n+362.79%；侨源\n股份拟投 31.58\n亿元建 600 吨\n一期、远期 3,600\n吨；新线认证按\n年算。",
         "窗口", "缺口最硬时，\n有产能才有货。"),
        ("晶圆厂", RED, "被卡住",
         "HBM 每层硅通孔\n都要填钨；3D\nNAND 层数越高\n越费气；一颗 AI\n芯片耗量约为\n普通逻辑芯片\n的 3 倍；气价\n再高，产线也\n不能停。",
         "刚需", "贵也得买，\n停线更贵。"),
        ("替代路线", TEAL, "局部行",
         "钼可替代 NAND\n字线；但钼前驱\n体需 6N—7N，常\n温固态、要高温\n加热；现有产线\n改造成本高；业\n内判断未来三\n到五年钨钼共\n存互补。",
         "慢变量", "替代要验证，\n不是换材料。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
