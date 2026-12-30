# -*- coding: utf-8 -*-
"""《75寸电视面板想涨价，笔电面板却要清半年库存》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "12 月面板：价格、采购与库存",
        source="来源：集邦咨询（2026-12-25）。",
        punch="同一张价格表，三种温度。",
        foot="说明：为集邦咨询 12 月面板价格预估口径。")

    kpi_row(ax, [
        ("三类面板价格", "0%", "12 月电视、显示器、笔电全平", RED),
        ("四季度品牌采购量", "-7%", "主要品牌面板采购量季减", NAVY),
        ("大尺寸门槛", "75 英寸+", "更愿意备货，有望率先酝酿涨价", SLATE),
        ("笔电库存去化", "至少半年", "品牌客户库存过多，一季度更弱", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "同一张价格表，三种处境", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("电视", "四季度品牌采购量季减 7%；75 英寸以上有望先涨；中小尺寸受存储涨价拖累"),
        ("显示器", "需求处于低点，年末库存管控优先，品牌客户难接受涨价"),
        ("笔电", "品牌客户上半年积极备货，库存至少半年去化，一季度需求更弱"),
        ("面板厂", "成本压力高、涨价难；已规划明年 2 月岁修减产，维护客户关系优先"),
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
        "三类面板",
        "电视、显示器、笔电：12 月的冷暖",
        source="来源：集邦咨询（2026-12-25）。",
        punch="75 英寸想涨，笔电要清半年库存。",
        foot="说明：为机构预估口径，实际价格以成交为准。")

    card(ax, 0.045, 0.240, 0.900, 0.360, LIGHT, face="white")
    ax.text(0.068, 0.562, "12 月面板市场的四条信息", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.544, 0.544], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("价格", "电视、显示器、笔电三类面板价格全面持平，无一上涨"),
        ("采购", "四季度主要品牌面板采购量季减 7%，一季度需求仍可能持平"),
        ("分化", "75 英寸以上大尺寸更愿备货、有望先涨；中小尺寸受存储器涨价拖累"),
        ("库存", "笔电品牌客户库存过多，至少需要半年去化，面板厂出货压力扩大"),
        ("减产", "面板厂规划明年 2 月岁修减产；对涨价态度渐趋保守"),
    ]
    y = 0.505
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.056

    save(fig, "图2_三类面板")


def fig3():
    fig, ax = page(
        "三层账",
        "电视、显示器、笔电：谁想涨、谁涨不动",
        source="来源：集邦咨询（2026-12-25）。",
        punch="想涨价的厂，遇上不想多买的客户。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("电视", NAVY, "75 英寸+",
         "12 月价格持平；\n四季度品牌\n采购量季减\n7%；一季度\n仍可能持平；\n75 英寸以上\n成客户较愿\n备货规格，\n有望率先酝酿\n涨价；中小\n尺寸受存储\n涨价影响。",
         "大尺寸想涨", "中小尺寸弱"),
        ("显示器", RED, "涨不动",
         "需求处于低点；\n年末库存管控\n是第一要务；\n面板厂成本\n压力高、寻求\n涨价，但品牌\n客户难以接受；\n12 月价格\n全面持平。",
         "想涨难涨", "需求在低点"),
        ("笔电", TEAL, "半年",
         "品牌客户上半年\n积极备货，\n手中库存过多；\n拉货动能低档；\n一季度需求\n可能更弱；\n至少需要半年\n去化库存；\n面板厂以维护\n客户关系为\n第一要务。",
         "清半年库存", "一季度更弱"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
