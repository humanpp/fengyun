# -*- coding: utf-8 -*-
"""《铜价十万一吨，电线厂每吨只赚一千二百元》配套图表

事实口径（电缆宝红本价 2026-12-03；长江现货 1# 铜 100740 元/吨为基准）：
  · 软铜线 101940 元/吨 = 铜 100740 + 加工 1200 元/吨。
  · ZC-YJV63 圆铜线 101740（加工 1000）、铜带 105740、XLPE 10700、钢带 5200。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "十万里的一千二",
        "电线按「铜价 + 加工费」计价",
        source="来源：电缆宝红本价 2026-12-03；长江现货 1# 铜为基准价。",
        punch="铜价怎么涨，电线厂都不多赚一分。",
        foot="说明：1200 元/吨为导体行业平均加工成本口径，企业间差异较大。")

    kpi_row(ax, [
        ("长江现货 1# 铜", "10.07万", "元/吨，计价基准", NAVY),
        ("导体加工成本", "1200元", "元/吨，拉丝退火包装", RED),
        ("加工费占比", "1.2%", "1200 ÷ 101940", TEAL),
    ], x0=0.045, y=0.590, w_each=0.270, h=0.150, gap=0.030)

    card(ax, 0.045, 0.320, 0.900, 0.195, LIGHT, face="white")
    ax.text(0.068, 0.482, "收入变大、毛利不变、资金更紧", fontsize=8.6,
            color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.464, 0.464], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.424, "铜价 9 万时垫 900 万，10 万时垫 1000 万——多出的 100 万要付利息。",
            fontsize=8.0, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "涨价的红利归上游，加工环节只赚效率钱。",
            fontsize=7.9, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_一千二")


def fig2():
    fig, ax = page(
        "一根电缆，八种材料",
        "每种材料都只赚自己的加工费",
        source="来源：电缆宝红本价 2026-12-03，以 ZC-YJV63 8.7/15KV 为例。",
        punch="电缆厂赚的，是把八种材料组合起来的钱。",
        foot="说明：材料价为含税基准价，实际采购随行情浮动。")

    columns(ax, [
        ("导体", RED, "10.17 万元/吨",
         "· 圆铜线 101740\n"
         "· 铜 100740\n"
         "· 加工 1000",
         "占比", "最贵的一项\n也是涨得最凶的"),
        ("屏蔽", NAVY, "10.57 万元/吨",
         "· 铜带 105740\n"
         "· 同为铜材\n"
         "· 随铜价同步",
         "特点", "双重依赖\n铜价"),
        ("绝缘与护套", TEAL, "0.7—1.15 万",
         "· XLPE 10700\n"
         "· PE 内外屏 9500\n"
         "· 护套 11500",
         "特点", "靠配方\n不靠资源"),
        ("铠装", SLATE, "5200 元/吨",
         "· 钢带 5200\n"
         "· 成本占比低\n"
         "· 波动也小",
         "特点", "最便宜\n最不起眼"),
    ], y=0.350, h=0.400, x0=0.045, gap=0.025, w=0.209)

    save(fig, "图2_一根电缆的材料")


def fig3():
    fig, ax = page(
        "一个不太好的循环",
        "加工费低，就很难往上走",
        source="来源：行业公开信息与红本价结构整理。",
        punch="不是不努力，是没有定价权。",
        foot="说明：本图为机制推演，非行业统计。")

    flow(ax, [
        ("加工费低", "1200 元/吨\n扣完成本所剩不多", SLATE),
        ("没钱研发", "材料配方\n工艺与认证都要钱", RED),
        ("只能做低端", "普通电线\n竞争最充分", NAVY),
        ("加工费更低", "越拼价格\n越没有积累", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "高端在哪：特种电缆", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("方向", "耐高温、耐腐蚀、阻燃、屏蔽、机器人用柔性电缆。"),
        ("溢价", "特种电缆的加工费，可能是普通电线的十倍。"),
        ("门槛", "材料配方、工艺积累、认证资质——都要钱。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.146, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_利润分布")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
