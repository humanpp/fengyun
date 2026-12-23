# -*- coding: utf-8 -*-
"""《DDR4停产一年涨了7倍：老内存反而比新内存贵》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "DDR4：停产之后的价格",
        source="来源：MemoryIndex 内存价格追踪（2026-12-21，数据源集邦现货 12-16）。",
        punch="老一代的内存，比新一代还贵。",
        foot="说明：美元/颗，现货价，不同规格与统计口径有差异。")

    kpi_row(ax, [
        ("DDR4 8Gb", "39.41美元", "同比 +712%", RED),
        ("DDR4 16Gb", "67.40美元", "同比 +551%", NAVY),
        ("DDR5 16Gb", "52.44美元", "比 DDR4 16G 便宜", TEAL),
        ("近30日涨跌", "-11.9%", "短期回调，同比仍 7 倍", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么老内存反而贵", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("停产", "原厂把 DDR4 产线转去做 DDR5 与 HBM，供给快速收缩"),
        ("刚需", "工控、网通、老 PC、嵌入式设备，设计定型换不了"),
        ("比价", "16G DDR4 卖 67.40 美元，16G DDR5 只卖 52.44 美元"),
        ("现货", "近 30 日回落一成，但同比仍涨 7 倍多"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.152, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "同比涨了多少",
        "同一张报价表上的三个规格",
        source="来源：MemoryIndex（2026-12-21，数据源集邦现货 12-16）。",
        punch="越老的那一代，涨得越猛。",
        foot="说明：同比涨幅，单位 %，现货价口径。")

    vbars(ax, [
        ("DDR4 8Gb\n（%）", 712, RED),
        ("DDR4 16Gb\n（%）", 551, NAVY),
        ("DDR5 16Gb\n（%）", 398.5, SLATE),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.140, gap=0.105,
        scale=800.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "DDR4 8Gb 同比 +712%，DDR5 16Gb 同比 +398%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "同一波涨价，老一代的涨幅比新一代高出八成。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_同比涨了多少")


def fig3():
    fig, ax = page(
        "三层账",
        "一根老内存的钱怎么分",
        source="来源：公开报道与行业资料整理。",
        punch="上游赚走利润，下游扛着库存。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("原厂", NAVY, "关掉老产线",
         "DDR4 产线改\n做 DDR5 与\n\nHBM。消费级\n\n产能被砍，\n\n现货只占整体\n\n市场一成左右。",
         "撤出", "不愁卖，\n长约价在涨。"),
        ("刚需买家", RED, "换不了",
         "工控机、网通\n设备、老 PC、\n\n嵌入式板卡，\n\n设计定型多\n\n年。换平台\n\n要重新验证。",
         "被卡", "量不大但\n非买不可。"),
        ("整机厂", TEAL, "扛库存",
         "PC 四季度涨\n5%—20%。采\n\n购改成取货当\n\n月定价。前期\n\n锁的高价料，\n\n行情反转就\n是压力。",
         "两头挤", "涨价压需\n求，库存高。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
