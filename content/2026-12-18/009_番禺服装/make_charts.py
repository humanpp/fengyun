# -*- coding: utf-8 -*-
"""《给希音做一件衣服赚 1 元，番禺 3.4 万家厂 7 天出样》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "极致效率，极致薄利",
        "番禺服装带的四个数",
        source="来源：连连国际（2026）、中国服装网（2026-09）、虎嗅（2026）。",
        punch="赚的不是利润，是“不停转”。",
        foot="说明：工厂收益为媒体采访口径，不同订单差异大。")

    kpi_row(ax, [
        ("服装企业", "3.4 万家", "其中制造 7,000 多家", NAVY),
        ("出样速度", "最快 7 天", "首单 100—200 件", TEAL),
        ("工厂收益", "1—5 元/件", "低时 1 元，OEM 2—3 元", RED),
        ("库存周转", "36 天", "未售库存低个位数", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "钱是怎么分的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("零售", "官网女装均价约 10—15 美元，价值空间 5%—10%"),
        ("账期", "常规 30 天，优质供应商最快 7 天回款"),
        ("外发", "番禺供应商 50% 以上订单外发到江西等地"),
        ("代价", "有工厂年底清掉 3 万件库存，只能贱卖"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "利润分布",
        "最上面薄，最下面更薄",
        source="来源：虎嗅（2026）、国盛证券（2026-11）、中国服装网（2026-09）。",
        punch="薄，是从最上面一直薄到最下面。",
        foot="说明：三个数口径不同：净利率、成本占比、供应商价值空间，仅作对照。")

    vbars(ax, [
        ("平台净利率\n（%）", 2.1, SLATE),
        ("履约成本占比\n（%）", 50.4, NAVY),
        ("供应商价值空间\n（%）", 7.5, RED),
    ], x0=0.115, base_y=0.385, max_h=0.275, width=0.135, gap=0.110,
        scale=60.0, label_size=7.8, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "2025 年平台营收突破 418 亿美元，活跃消费者 2.73 亿", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条单位 %，口径不同（净利率、成本占比、价值空间），柱高按 60 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_利润分布")


def fig3():
    fig, ax = page(
        "三种角色",
        "谁在撑着“快”",
        source="来源：公开资料整理。",
        punch="订单慢下来，薄利就立刻变成亏损。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("平台", NAVY, "拼的是周转",
         "净利率 2.1%，\n\n履约占成本 50.4%。\n\n库存 36 天、\n\n未售低个位数。\n\n款式超 200 万个，\n\n日均上新 4,700 款。\n\n靠周转代替毛利。",
         "风险", "关税与合规\n一动就压缩净利。"),
        ("工厂", RED, "靠现金流活着",
         "一件 1—5 元，\n\n有的只赚 1 元。\n\n首单 100—200 件，\n\n5 天返单。\n\n账期 30 天，\n\n最快 7 天回款。\n\n钱转得快才活。",
         "弱点", "一次库存失误\n就吃掉利润。"),
        ("面辅料与物流", TEAL, "两边都在收",
         "面料价格\n\n被平台派人核价，\n\n报价不符就杀价。\n\n订单碎、换款快，\n\n调机打样成本\n\n摊到每一件上。",
         "现实", "薄利的上游\n同样没有余粮。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三种角色")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
