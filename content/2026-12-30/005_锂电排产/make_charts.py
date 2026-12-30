# -*- coding: utf-8 -*-
"""《12月锂电排产降17.6%，46家电池厂没有一家加产》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "2026 年 12 月锂电排产：主动收缩",
        source="来源：光大期货、广东省电池行业协会、同花顺（2026-12）。",
        punch="排产降 17.6%，开工率 66.2%。",
        foot="说明：排产为机构统计口径，开工率为样本企业加权。")

    kpi_row(ax, [
        ("12 月锂电总排产", "266GWh", "环比 -17.6%，回到 6 月水平", RED),
        ("46 家电池厂加权开工率", "66.2%", "12 月排产环比无一增长", NAVY),
        ("1 月铁锂排产", "57.81 万吨", "环比再降 4.8%", TEAL),
        ("锂盐厂周度开工率", "53.94%", "较上周降 2.68 个百分点", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "年底为什么掉下来：四件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("动力", "车企 12 月提货放缓，动力电芯排产环比 -5.9%"),
        ("储能", "储能电芯排产环比 +0.93%，独木难撑大局"),
        ("正极", "铁锂 12 月 60 万吨出头，1 月再降到 57.81 万吨"),
        ("资金", "年底回款、结账、控现金流，能晚发的货就晚发"),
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
        "铁锂排产",
        "磷酸铁锂月度排产（万吨）",
        source="来源：锂电数据（2026-12）。",
        punch="12 月 60 万吨出头，1 月再降 4.8%。",
        foot="说明：12 月为预计数（60—60.7 万吨取中值），1 月为预测值。")

    vbars(ax, [
        ("12 月（预计）", 60.35, NAVY),
        ("1 月（预计）", 57.81, RED),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.200, gap=0.110,
        scale=70.0, label_size=7.8, value_size=10.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "正极厂维持约一周的低库存，按需交付、不主动累库",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "下游电池厂一减产，正极材料厂第一个跟着减；铁锂是感受最直接的环节。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_铁锂排产")


def fig3():
    fig, ax = page(
        "三层账",
        "锂电这条链：锂盐、正极、电芯",
        source="来源：公开报道（2026-12）。",
        punch="上游减产托住价格，下游减产压住订单。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("锂盐", NAVY, "减产托价",
         "周度开工率\n53.94%；\n碳酸锂 8.85\n万元一吨；\n库存降到低位；\n津巴布韦\n2027 年起\n禁锂精矿出口；\n价格下不去。",
         "卡点", "成本托底"),
        ("正极", RED, "按需交付",
         "磷酸铁锂\n12 月 60 万吨；\n1 月 57.81\n万吨；\n维持约一周\n低库存；\n不主动累库；\n加工费被压；\n价格随锂震荡。",
         "卡点", "两头受挤"),
        ("电芯", TEAL, "主动收缩",
         "12 月总排产\n266GWh，\n环比 -17.6%；\n46 家开工率\n66.2%；\n动力电芯\n-5.9%；\n储能电芯\n+0.93%。",
         "结果", "控库存"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
