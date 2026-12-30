# -*- coding: utf-8 -*-
"""《手机扩容的存储芯片从800涨到1500，换机的人变少了》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "一台旧手机背后的账",
        source="来源：齐鲁晚报（2026-12-24）、观点网（2026-12-24）、腾讯新闻。",
        punch="芯片涨 700 元，换机周期拉到 42 个月。",
        foot="说明：出货量与换机周期为机构统计口径。")

    kpi_row(ax, [
        ("1TB 存储芯片", "800→1,500 元", "扩容采购成本", RED),
        ("平均换机周期", "42 个月", "较 5 年前接近翻倍", NAVY),
        ("三季度全球手机出货", "约 2.55 亿台", "同比少近 7,000 万台", SLATE),
        ("1—11 月国内出货", "2.39 亿部", "同比 -15.2%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么大家不换新了", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("更贵", "存储芯片涨价传到整机售价，新机普遍上调"),
        ("更耐", "旧机日常使用还能撑，换机动力不足"),
        ("维修火", "扩容、换电池成了“不换新”的替代方案"),
        ("更久", "国内换机周期突破 42 个月，接近 5 年前的两倍"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.160, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "扩容账",
        "一颗 1TB 芯片的采购价（元）",
        source="来源：齐鲁晚报（2026-12-24）。",
        punch="涨了近九成，维修商和团购客户互相赌时间。",
        foot="说明：为媒体报道的维修商采购口径，非厂商官方报价。")

    vbars(ax, [
        ("此前采购价", 800, TEAL),
        ("最高采购价", 1500, RED),
    ], x0=0.220, base_y=0.385, max_h=0.275, width=0.240, gap=0.190,
        scale=1750.0, label_size=9.0, value_size=12.0, unit="元")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "涨幅近九成：800 元 → 最高 1,500 元",
            fontsize=8.4, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "消费者提前团购、一个月后到店，芯片成本已涨，差额由维修商承担。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_扩容账")


def fig3():
    fig, ax = page(
        "三层账",
        "涨价之后，谁改了什么",
        source="来源：齐鲁晚报、观点网、凤凰网科技（2026-12-24）。",
        punch="新机卖“新”，旧机卖“还能用多久”。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("手机厂", NAVY, "卖得少了",
         "三季度全球出货约\n2.55 亿台、同比少\n近 7,000 万台；国\n内 1—11 月出货\n2.39 亿部、-15.2%；\n机构预计 2027 年\nPC +4.9%、平板\n+13.4%。",
         "缩量", "新机变贵，换机\n变慢。"),
        ("维修与扩容", RED, "生意多了",
         "1TB 存储芯片\n800→1,500 元；扩\n容、换电池需求上\n升；但团购锁价与\n到店时差，让小店\n承担涨价风险。",
         "逆周期", "需求来了，利润\n被芯片吃掉。"),
        ("消费者", TEAL, "换机变慢",
         "平均换机周期突破\n42 个月，较 5 年\n前接近翻倍；旧机\n还能用就不换；游\n戏机、平板、笔记\n本也在涨。",
         "再撑撑", "涨价改变了\n习惯。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
