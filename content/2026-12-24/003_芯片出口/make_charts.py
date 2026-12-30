# -*- coding: utf-8 -*-
"""《出口额翻倍、数量只多4%：芯片成了第一大出口商品》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "芯片出口：额翻倍，量没动",
        source="来源：海关总署（转引自中国机电商会、经济观察网、南方周末）。",
        punch="出口额翻倍的钱，一大半是存储涨价。",
        foot="说明：为 2026 年前 8 个月海关统计口径。")

    kpi_row(ax, [
        ("集成电路出口额", "2,567.5 亿美元", "前 8 个月，同比 +103.9%", NAVY),
        ("出口数量", "2,425 亿个", "同比 +4.1%", SLATE),
        ("单颗出口均价", "1.06 美元", "去年同期约 0.5 美元", RED),
        ("存储芯片占出口额", "约 71%", "同比 +230%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "出口结构：三类芯片", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("存储器", "约 1,828 亿美元，占 71.1%，同比 +229.9%"),
        ("处理器", "440.2 亿美元，占 17.1%，同比 -1.5%"),
        ("其他", "265.6 亿美元，占 10.3%，同比 +14.2%"),
        ("目的地", "前五：中国香港、越南、韩国、中国台湾、马来西亚"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "增速对照",
        "出口额、单价、数量的增速（%）",
        source="来源：海关总署、对外经贸大学数字经济实验室（转引自媒体）。",
        punch="额 +103.9%，量 +4.1%：多出来的是价格。",
        foot="说明：为 2026 年前 8 个月同比口径。")

    vbars(ax, [
        ("出口额", 103.9, NAVY),
        ("单价", 95.8, RED),
        ("数量", 4.1, SLATE),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.180, gap=0.100,
        scale=115.0, label_size=8.6, value_size=11.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "8 月单月出口 407.3 亿美元，同比 +129.8%，首破 400 亿美元",
            fontsize=8.4, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "前 8 个月出口额已超 2025 年全年（2,019 亿美元），稳居第一大出口商品。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_增速对照")


def fig3():
    fig, ax = page(
        "两面",
        "出口第一，进口更大",
        source="来源：海关总署、国家统计局（转引自媒体）。",
        punch="出口证明成熟制程，进口提醒先进制程。",
        foot="说明：出口为前 8 个月、进口为前 7 个月，口径不同。")

    columns(ax, [
        ("出口", NAVY, "2,567 亿美元",
         "前 8 个月同比\n+103.9%；8 月单\n月 407.3 亿美元；\n存储占约 71%、\n同比 +230%；单颗\n均价 1.06 美元；\n目的地以东南亚、\n东亚组装基地为主。",
         "第一大", "撑起出口的是\n存储。"),
        ("进口", RED, "3,618 亿美元",
         "前 7 个月同比\n+58.3%；贸易逆差\n1,458 亿美元；进\n口集中在高端处理\n器、先进逻辑、高\n端模拟芯片；绝对\n规模仍远大于出\n口。",
         "逆差", "高端制程仍\n依赖。"),
        ("产量", TEAL, "日产 17 亿块",
         "8 月产量 529 亿\n块、同比 +20.6%；\n前 8 个月 3,860\n亿块、+22.3%；\n2025 年全年\n4,842.8 亿块；\n1—8 月制造业投\n资 +12.0%。",
         "底盘", "价格是风，产\n能是船。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_两面")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
