# -*- coding: utf-8 -*-
"""《空调里的制冷剂涨到6.8万，2027年配额继续冻结》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "制冷剂 2026：配额锁死，价格上行",
        source="来源：卓创资讯、隆众资讯、生态环境部（2026-12）。",
        punch="R32 6.8 万、R134a 6.8 万，2027 年配额不增。",
        foot="说明：价格为内贸挂牌或主流成交区间口径。")

    kpi_row(ax, [
        ("R32 内贸报价", "6.8 万元/吨", "12 月 11 日起涨 2500 元", RED),
        ("R134a 主流价", "6.8 万元/吨", "12 月 11 日起涨 3000 元", NAVY),
        ("2027 HFCs 生产配额", "18.53 亿吨 CO2e", "与 2026 年持平", TEAL),
        ("11 月 R125 出口", "8,471 吨", "同比 +39.1%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "涨价的三层逻辑", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("配额", "生产总量与 2026 年持平，R32、R125、R134a 还各减几百吨"),
        ("成本", "萤石同比 +6%、氢氟酸同比 +11%，原料端一起抬"),
        ("供给", "12 月部分厂检修，短期供给更紧"),
        ("出口", "海外补库带动出口，印度对 R125 加征反倾销税"),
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
        "五种制冷剂",
        "主流制冷剂价格（元/吨，2026 年 12 月）",
        source="来源：卓创资讯、隆众资讯、国信证券（2026-12-29）。",
        punch="R134a、R32 站上 6 万，R22 只有 1.8 万。",
        foot="说明：取 12 月均价或主流报价中值，不同规格略有差异。")

    vbars(ax, [
        ("R22", 17724, SLATE),
        ("R32", 64500, RED),
        ("R410A", 56500, NAVY),
        ("R125", 52500, TEAL),
        ("R134a", 65000, RED),
    ], x0=0.050, base_y=0.385, max_h=0.275, width=0.120, gap=0.075,
        scale=80000.0, label_size=7.2, value_size=8.6, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "2024 年 R32 还在 2 万元一吨，如今 6.8 万",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "配额只减不增，价格台阶式上行；下游空调按长协锁量，售后刚需照买。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_五种制冷剂")


def fig3():
    fig, ax = page(
        "三层账",
        "制冷剂这条链：萤石、制冷剂厂、空调",
        source="来源：公开资料（2026-12）。",
        punch="配额在上游手里，成本传到下游。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("原料", NAVY, "跟着涨",
         "萤石 97%\n3600 元一吨、\n同比 +6%；\n氢氟酸\n1.45 万元、\n同比 +11%；\n二氯甲烷\n2650—3000 元；\n环保趋严、\n供给偏紧。",
         "卡点", "资源约束"),
        ("制冷剂厂", RED, "拿配额",
         "R32 6.8 万、\nR134a 6.8 万、\nR125 7 万；\n2027 配额\n总量冻结；\nR32 -878 吨、\nR125 -903 吨、\nR134a -683 吨；\n配额就是资产。",
         "卡点", "定价权集中"),
        ("下游", TEAL, "只能接受",
         "空调长协锁量；\n售后加氟刚需；\n一台 1.5 匹\n冷媒约 0.8—\n1.2 公斤；\nR410A 新机\n用量降、\n售后用量升；\n印度反倾销。",
         "结果", "成本下传"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
