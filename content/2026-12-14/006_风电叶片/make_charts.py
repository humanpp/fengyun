# -*- coding: utf-8 -*-
"""《风机叶片做到 130 米，卡在模具和公路上》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "叶片的长度台阶",
        "长度增速快于功率增速",
        source="来源：行业公开资料 2026；三个皮匠报告。",
        punch="行业优先做长叶片，因为这是提升发电量最便宜的办法。",
        foot="说明：长度为行业主流机型配套区间，各整机商设计不同。")

    kpi_row(ax, [
        ("陆上主流", "82—95 米", "5—8 兆瓦机型", NAVY),
        ("海上主流", "125—135 米", "20 兆瓦级", RED),
        ("量产最长陆上", "126 米", "已下线", SLATE),
        ("长度年增速", "4.2%", "快于功率 2.9%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么一直往上推", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("面积", "叶轮直径翻倍，扫风面积变成 4 倍。"),
        ("成本", "发电量上去了，度电成本就下来了。"),
        ("拐点", "超过 100 米，运输、模具、载荷同时恶化。"),
        ("事实", "物理学开始收费：载荷按立方级上升。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_叶片的长度台阶")


def fig2():
    fig, ax = page(
        "两道硬约束",
        "模具决定产能，公路决定布局",
        source="来源：行业报告 2026；国内首套分段式 120 米叶片下线报道。",
        punch="分段不是更先进，是被运输逼出来的妥协。",
        foot="说明：公路限长为常规通行口径，超限运输需专项许可。")

    columns(ax, [
        ("第一道", RED, "模具",
         "一套大型模具\n投入以千万元计。\n\n新机型就要\n新模具。\n\n高端模具国产化\n不足 45%。\n\n维修要等 14 天。",
         "结果", "产能被模具卡住，\n行业高度集中。"),
        ("第二道", NAVY, "运输",
         "公路限长约 75 米。\n\n130 米只能\n分段或就近建厂。\n\n分段占比\n约 6.7%。\n\n连接段是\n新的薄弱点。",
         "结果", "工厂跟着项目走，\n不跟着原料走。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.440)

    save(fig, "图2_两道硬约束")


def fig3():
    fig, ax = page(
        "四道坎",
        "一道比一道贵",
        source="来源：行业报告 2026；国内政策与欧洲行业承诺。",
        punch="大件、非标、锁价、重资产——四件事叠在一起。",
        foot="说明：碳纤维价格为玻纤的约 20 倍，碳玻混杂为当前主流。")

    vbars(ax, [
        ("原材料\n占制造成本", 65, NAVY),
        ("碳纤维\n主梁渗透率", 28, TEAL),
        ("叶片回收\n商业化率", 3, RED),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=80.0, label_size=8.2, value_size=12.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "2027 年起新装叶片可回收率要达 90%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "欧洲自 2026 年 1 月起对叶片实施填埋禁令；回收商业化率仍不足 3%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_四道坎")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
