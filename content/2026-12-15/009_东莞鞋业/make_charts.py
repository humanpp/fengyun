# -*- coding: utf-8 -*-
"""《一双运动鞋赚 5 块 1，东莞鞋厂把新产能全押到了印尼》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "一双鞋的账",
        "5 块 1，占售价 1%—2%",
        source="来源：同花顺财经 2026-12-12；南方财经 2026-11-30。",
        punch="不是赚得少，是根本经不起波动。",
        foot="说明：单双利润为按净利润与销量折算的测算值。")

    kpi_row(ax, [
        ("2025 销量", "5,175 万双", "国内第二", NAVY),
        ("收入", "超 58 亿元", "全球前七", SLATE),
        ("单双利润", "约 5.1 元", "测算值", RED),
        ("前五大客户", "超 86%", "连续三年", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么压得这么薄", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("成本", "原料、人工、模具折旧、管理财务费用。"),
        ("售价", "由品牌方定，出厂均价被持续压低。"),
        ("结构", "客户集中 + 议价权在对方 = 利润被压到极限。"),
        ("敏感", "汇率动 2%、人工涨 5%、晚交一周，利润就没了。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_一双鞋的账")


def fig2():
    fig, ax = page(
        "产能的地理",
        "组装南移，链条留下",
        source="来源：裕元集团 2026 中期业绩公开数据。",
        punch="东南亚的组装集群，是中国产业链向南伸出的一条腿。",
        foot="说明：为某全球代工巨头 2026 上半年鞋履出货量地区分布。")

    vbars(ax, [
        ("印尼", 52.0, RED),
        ("越南", 33.0, NAVY),
        ("中国大陆", 9.0, GRAY),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=60.0, label_size=8.2, value_size=12.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "巅峰时期东莞高埗一地超十万工人，如今只剩两座厂", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "但化纤占全球七成、面料自给率 95%，越南鞋业原材料 70%—75% 靠进口。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_产能的地理")


def fig3():
    fig, ax = page(
        "两条路",
        "留下的是链条，迁走的是工序",
        source="来源：公司公开材料与行业报道 2026。",
        punch="出海不是降本，是准入。",
        foot="说明：应收账款与存货占比为 2025 年末占流动资产比例。")

    columns(ax, [
        ("出海", RED, "印尼 + 越南",
         "募资 11.09 亿元。\n\n印尼二厂一期\n年产 600 万双。\n\n越南玉乐\n3,000 万双鞋底。\n\n67.41% 产能\n仍在中国。",
         "目的", "拿订单份额，\n不是单纯降本。"),
        ("自动化", NAVY, "机器换人",
         "3D 打印模具：\n两周 → 48 小时。\n\n成型线 260 双/小时。\n\n鞋底工序\n十余道 → 三道。",
         "前提", "订单够多，\n才摊得薄。"),
        ("资产负债表", TEAL, "76% 是水",
         "应收账款 12.53 亿，\n占流动资产 42.2%。\n\n存货 10.21 亿，\n占 34.36%。\n\n账期由对方定。",
         "本质", "替品牌方\n垫资。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_两条路")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
