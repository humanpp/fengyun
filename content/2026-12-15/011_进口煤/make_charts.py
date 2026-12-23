# -*- coding: utf-8 -*-
"""《印尼煤比国产煤只便宜 18 块，进口煤的价差没了》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "价差只剩 18 块",
        "对一船几万吨的煤来说，这是误差",
        source="来源：CCTD 2026 年第 43 期；Mysteel 2026-12-10。",
        punch="价差收窄不是印尼煤便宜了，是印尼煤变贵了。",
        foot="说明：印尼煤为 Q3800 电厂投标价，内贸煤为北港运至华南到岸价。")

    kpi_row(ax, [
        ("印尼煤 Q3800", "702 元/吨", "电厂最低投标价", NAVY),
        ("内贸煤 Q3800", "约 720 元/吨", "北港运至华南到岸", SLATE),
        ("价差", "约 18 元", "11 月中旬为 5—10 元", RED),
        ("进口现货", "81—83 美元", "FOB 巴拿马货盘", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "到岸成本的三块", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("FOB 价", "印尼 Nar3800K，12 月巴拿马货盘 81—83 美元/吨。"),
        ("海运费", "印尼南加—广州巴拿马船 12.3 美元/吨，还在涨。"),
        ("税费港杂", "进口环节的固定成本，随政策调整。"),
        ("结论", "矿价、运费、汇率三件事，电厂一件都控不了。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.175, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_价差的收窄")


def fig2():
    fig, ax = page(
        "运费涨了三成",
        "运价是大宗商品的隐形税率",
        source="来源：CCTD 2026-12-10（沿海煤炭运价指数 1,216.18 点）。",
        punch="运价一涨，进口煤的价差就被吃掉。",
        foot="说明：月环比涨幅为分航线运价环比，12 月上旬口径。")

    vbars(ax, [
        ("秦皇岛—广州\n月环比", 26.0, RED),
        ("秦皇岛—上海\n月环比", 30.0, NAVY),
        ("秦皇岛—南京\n月环比", 23.0, TEAL),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=38.0, label_size=8.2, value_size=12.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "四个原因叠加：封航、冷空气、需求转内贸、外贸分流运力", fontsize=8.2, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "港口库存 5,950 万吨、连降 4 周、同比降超 15%；但电厂并不缺煤。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_运价与库存")


def fig3():
    fig, ax = page(
        "僵持",
        "卖方在挺价，买方不着急",
        source="来源：CCTD、Mysteel 2026-12。",
        punch="僵持不是均衡，是下一轮波动的起点。",
        foot="说明：库存与运价为当期公开数据，随时段波动。")

    columns(ax, [
        ("卖方", NAVY, "印尼矿方",
         "报价坚挺，\n挺价情绪不改。\n\n矿方有库存压力，\n也有产量任务。\n\n但中国买家\n压价力度增强。",
         "态度", "不愿降价。"),
        ("买方", RED, "沿海电厂",
         "库存充裕，\n有长协、有替代。\n\n批量释放远期\n采购需求，\n但仅个别拿货。\n\n维持刚需。",
         "态度", "不着急买。"),
        ("结果", TEAL, "窄幅上行",
         "价格由\n最先撑不住\n的一方决定。\n\n短期或窄幅上涨，\n但整体涨幅\n或有限。",
         "判断", "卖方先松\n的概率更大。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_僵持")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
