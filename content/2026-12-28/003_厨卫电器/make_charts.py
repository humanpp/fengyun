# -*- coding: utf-8 -*-
"""《顺德厨卫厂提前放假：一台油烟机要等8到10年才换》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "厨卫电器：补贴退坡后的零售额",
        source="来源：中厨号（2026-12）、万和电气 2025 年年度报告。",
        punch="补贴把需求挪到前面，退坡后要还。",
        foot="说明：零售额增速为 2025 年数据；提前放假为 2026 年底行业走访口径。")

    kpi_row(ax, [
        ("2025 上半年", "+2%—3%", "能效补贴仍在发力", NAVY),
        ("2025 三季度", "-6.5%", "补贴资金收紧", RED),
        ("2025 四季度", "跌超 12%", "补贴完全退出后", RED),
        ("换新周期", "8—10 年", "空调 5—6 年、冰箱 6—7 年", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么工厂提前放假：三件事同时发生", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("新装少", "新房交付放缓，装修带动的厨卫新装需求减少"),
        ("换新慢", "厨卫换新周期 8—10 年，旧机不坏，用户不换"),
        ("补贴退", "以旧换新提前释放需求，退坡后订单回落"),
        ("两头挤", "品牌压订单、压代工价；线下没人流、线上没利润"),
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
        "换新周期",
        "几类家电的换新周期（年，中值）",
        source="来源：万和电气 2025 年年度报告。",
        punch="厨卫 8—10 年，比空调、冰箱长两到四年。",
        foot="说明：为年报援引的行业口径，不同产品、不同家庭存在差异。")

    vbars(ax, [
        ("厨卫电器", 9.0, RED),
        ("冰箱", 6.5, NAVY),
        ("空调", 5.5, TEAL),
    ], x0=0.160, base_y=0.385, max_h=0.275, width=0.200, gap=0.150,
        scale=10.0, label_size=8.2, value_size=11.0, unit=" 年")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "换新周期越长，需求越依赖「新装」和「坏掉才换」",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "厨卫核心技术迭代慢、交互频次低；新房交付一慢，整条链就慢下来。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_换新周期")


def fig3():
    fig, ax = page(
        "三层账",
        "厨卫这条链：代工、品牌、渠道",
        source="来源：中厨号（2026-12）、公开资料。",
        punch="订单少三成，利润可能少得更多。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("代工厂", NAVY, "赚加工费",
         "给品牌代工；\n原料现款买、\n工资按月发、\n回款有账期；\n订单少，固定\n成本摊不薄；\n品牌先砍订单\n再压代工价。",
         "处境", "两头受挤"),
        ("品牌厂", RED, "守渠道",
         "线下客流减少、\n成交周期拉长；\n线上流量贵、\n价格战激烈、\n退货率高；\n既要保渠道，\n又要保利润和\n现金流。",
         "处境", "两头花钱"),
        ("渠道", TEAL, "看动销",
         "经销商备货\n意愿下降；\n终端动销放缓；\n工厂放假后，\n配件供应与\n售后节奏也\n跟着改变。",
         "信号", "排产表先冷"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
