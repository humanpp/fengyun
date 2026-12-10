# -*- coding: utf-8 -*-
"""《干法电极省三成成本，头几年却要扔掉八成粉料》配套图表

事实口径：
  · 干法理论制造成本下降约 30%，能耗降 40%—50%，设备投资减四成。
  · 早期干法正极损耗率 70%—80%，湿法不足 2%；特斯拉全干法良率突破 92%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "两个账",
        "干法电极的理论与实际",
        source="来源：三个皮匠报告《2026 年大圆柱电池发展白皮书》《动力电池制造成本》2026。",
        punch="理论成本是良率 100% 的账，实际成本要除以良率。",
        foot="说明：损耗率为早期干法正极的公开分享数据，非当前全行业水平。")

    kpi_row(ax, [
        ("理论制造成本降", "约 30%", "能耗降 40%—50%", NAVY),
        ("早期粉料损耗", "70%—80%", "未附着到辊上的粉料", RED),
        ("湿法材料损耗", "不足 2%", "同一道工序", SLATE),
        ("2026 年全干法良率", "突破 92%", "特斯拉得州工厂", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么制造降三成，电芯只降 12%", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("省掉的是", "制浆、涂布、烘干三道工序，以及溶剂回收系统。"),
        ("占比是三成", "材料成本占电芯七成，制造只占三成。"),
        ("所以换算", "制造降三成，摊到电芯总成本上就是约 12%。"),
        ("一句话", "干法降的是制造，而制造在总成本里只是小头。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_两个账")


def fig2():
    fig, ax = page(
        "损耗的反差",
        "同一道工序的材料损耗率（%）",
        source="来源：三个皮匠报告《2026 年大圆柱电池发展白皮书》2026。",
        punch="早期干法正极，每 10 公斤粉料粘不住七八公斤。",
        foot="说明：干法取区间下限 70%，实际区间为 70%—80%。")

    hbars(ax, [
        ("干法正极（早期）", 70, RED),
        ("湿法工艺", 2, NAVY),
    ], x_right=0.800, y_top=0.690, step=0.110, bar_h=0.070,
        value_fmt="{}%", label_size=8.6, value_size=9.4, scale=70.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "为什么正极比负极难这么多", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("材料太硬", "磷酸铁锂与三元颗粒硬、脆、塑性差，辊压时不易贴合，膜容易开裂掉粉。"),
        ("膜厚不均", "成膜靠辊压，辊缝均匀性直接决定膜厚，膜厚一不均一致性就崩。"),
        ("粘结剂失效", "PTFE 在高电压强氧化环境里容易分解，粘结力下降，寿命与安全都受影响。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_损耗的反差")


def fig3():
    fig, ax = page(
        "干法四步",
        "把三道工序合成一步",
        source="来源：公司公开信息与行业公开资料整理 2026。",
        punch="省掉溶剂与烘箱，也省掉了容错空间。",
        foot="说明：为干法电极的典型工序划分，不同方案细节有差异。")

    flow(ax, [
        ("干式混料", "粉料与粘结剂\n不加水不加溶剂", RED),
        ("纤维化", "剪切力把 PTFE\n拉成细纤维", NAVY),
        ("成膜", "粉体被纤维网住\n形成自支撑膜", SLATE),
        ("复合辊压", "压到集流体上\n一步完成", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "良率的临界点在哪", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("理论降 30%", "若单件成本从 100 降到 70，则良率 80% 时实际为 87.5。"),
        ("临界点约 70%", "70 除以 0.7 等于 100，与湿法打平。"),
        ("92% 的意义", "跨过了临界线，优势才真正显现，才敢扩产。"),
        ("一句话", "新工艺的经济性不是算出来的，是爬出来的。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.212, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_干法四步")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
