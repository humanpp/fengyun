# -*- coding: utf-8 -*-
"""《功率做到 802 瓦，异质结还是没赢下主流》配套图表

事实口径：
  · HJT 需功率 780W 以上且成本与 TOPCon 3.0 相当。
  · 通威 THL-HJT 平均 770W、最高 802.43W、全面积效率 25.83%。
  · 银浆成本 0.2 → 0.05 元/W；靶材 0.045 → 0.015 元/W；单瓦成本较 2024 年降 14%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, hbars, columns)


def fig1():
    fig, ax = page(
        "两个条件",
        "异质结要过的两道关",
        source="来源：通威股份 2026 年第九届国际异质结大会公开演讲。",
        punch="功率过了，成本还在路上。",
        foot="说明：802.43W 为最高纪录，770W 为平均功率，非同一指标。")

    kpi_row(ax, [
        ("功率门槛", "780 瓦", "组件功率要推到此线以上", SLATE),
        ("最高功率", "802.43 瓦", "全面积效率 25.83%", RED),
        ("平均功率", "770 瓦", "客户买的是平均值", NAVY),
        ("另一个条件", "成本相当", "要与 TOPCon 3.0 打平", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "客户不按参数排序，按每瓦成本排序", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("第一关｜性能", "功率够高，系统端就能省 BOS：同样的地、同样的支架装更多瓦。"),
        ("第二关｜成本", "单瓦成本要与主流相当甚至更低，客户才没有理由不换。"),
        ("现实", "只过一关，只能做示范；两关都过，才能规模化。"),
        ("一句话", "HJT 现在的位置，是过了第一关，卡在第二关。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.212, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_两个条件")


def fig2():
    fig, ax = page(
        "三条降本线",
        "相对此前的降幅（%）",
        source="来源：东方日升与行业测算，经三个皮匠报告 2026 引述。",
        punch="银降 75%、靶材降 67%，单瓦成本才降 14%。",
        foot="说明：三项基数不同，不可相加；单瓦成本为 2024 年对比口径。")

    hbars(ax, [
        ("银浆成本", 75, RED),
        ("靶材成本", 67, NAVY),
        ("单瓦总成本", 14, SLATE),
    ], x_right=0.800, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="-{}%", label_size=8.6, value_size=9.4, scale=75.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "为什么单项降得多、总量降得少", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("银", "低温银浆导电性弱于高温浆，单位耗量天然更高，所以降银空间大。"),
        ("靶材", "透明导电膜离不开靶材，而靶材是稀有金属，成本占比不低。"),
        ("总量", "两项各降六七成，摊到单瓦总成本上只剩 14%，因为其他成本没动。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_三条降本线")


def fig3():
    fig, ax = page(
        "三道门槛",
        "为什么参数领先拿不到订单",
        source="来源：通威股份公开演讲 2026；行业公开资料。",
        punch="追平不是目标，不可替代才是。",
        foot="说明：实证数据为公司自建电站结果，不同气候与方案差异较大。")

    columns(ax, [
        ("门槛一", NAVY, "换产线的钱",
         "TOPCon 可从 PERC 产线\n技改而来\n投资远小于新建\nHJT 要新建产线\n是重资产决策",
         "不是技术问题", "是投资问题\n行业不赚钱时谁愿重投"),
        ("门槛二", RED, "移动靶",
         "要打平的是\nTOPCon 3.0\n而 TOPCon 也在升级\n效率在提、成本在降\n目标一直在跑",
         "追平是假目标", "对手不会\n站着等你"),
        ("门槛三", TEAL, "场景定价",
         "温度系数更好\n高温高辐照下占优\n四类气候已做实证\nUV60 衰减 1.2% 内\n叠层底座是 838W",
         "换一个战场", "不是替代\n是补位"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三道门槛")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
