# -*- coding: utf-8 -*-
"""《一天租金 38 万美元，海上风电卡在一艘船上》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "船的稀缺",
        "有钱也不一定租得到",
        source="来源：三个皮匠报告、克拉克森 2026。",
        punch="95% 的利用率意味着几乎没有闲置。",
        foot="说明：日租金为大型自升式船型，欧洲高端更高。")

    kpi_row(ax, [
        ("在役安装船", "约 142 艘", "15MW 以上 54 艘", NAVY),
        ("日租金", "38 万美元", "欧洲高端 50 万欧元", RED),
        ("顶级报价", "52.5 万美元", "部分项目单日", SLATE),
        ("利用率", "91% / 95%", "全船队 / 大吊力船", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "一天租金能买什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("一台风机", "整套安装要 2—4 天，光船费 76 万—152 万美元。"),
        ("待机费", "50 万千瓦项目，等风机一年可能多花 1,200 万元。"),
        ("造价", "单船约 4.2 亿美元，比上一代高 31%。"),
        ("回报", "按 50 万欧元/天、年 300 天算，回收期约 3.5 年。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_船的稀缺")


def fig2():
    fig, ax = page(
        "三道门槛",
        "从“有船”到“能去深远海装”",
        source="来源：三个皮匠报告 2026。",
        punch="每过一道门槛，可用的船就少一批。",
        foot="说明：四档为不同统计口径下的有效供给，非同一集合。")

    vbars(ax, [
        ("含在建造船", 72, GRAY),
        ("自升式", 45, SLATE),
        ("6MW 以上", 28, NAVY),
        ("万吨级持证", 14, RED),
    ], x0=0.080, base_y=0.385, max_h=0.275, width=0.100, gap=0.070,
        scale=80.0, label_size=8.2, value_size=11.0, unit="艘")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "三道门槛：吊装能力、作业水深、动力定位", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "起重机、DP3 动力定位、桩腿升降系统，对外依存度仍在 60% 以上。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三道门槛")


def fig3():
    fig, ax = page(
        "中国的强项与短板",
        "船是我们造的，高端船我们也不够",
        source="来源：行业公开报告 2026；克拉克森。",
        punch="真正缺的是 WTIV，投入最多的也是 WTIV。",
        foot="说明：订单占比为全球风电安装船手持订单口径。")

    columns(ax, [
        ("建造", TEAL, "82%",
         "全球风电安装船\n手持订单，\n中国船厂占 82%。\n\n2025 年新承接\n34 座中占 22 座。\n\n建造周期 28 个月。",
         "强项", "船是我们造的。"),
        ("运营", RED, "缺口 45%",
         "国内 6MW 以上\n自升式平台船\n仅 28 艘。\n\n万吨级持证\n仅 14 艘，\n其中不足 12 艘\n能适应深远海。",
         "短板", "高端运力\n自己也不够。"),
        ("未来", NAVY, "260 亿美元",
         "到 2028 年底，\n全球投入超\n260 亿美元建新船。\n\n210 亿造 70 艘\nWTIV。",
         "含义", "2028 年后\n可能反转。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_中国的强弱项")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
