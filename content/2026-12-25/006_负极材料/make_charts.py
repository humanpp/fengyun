# -*- coding: utf-8 -*-
"""《负极卖得多了利润却少了46%，一吨人造石墨赚不到一千》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "四个数",
        "负极：卖得多了，赚得少了",
        source="来源：隆众资讯（2026-12-21）、我的钢铁网（2026-12-24）。",
        punch="营收 +44%，净利 -46%。",
        foot="说明：中科星城数据为 2026 年上半年口径。")

    kpi_row(ax, [
        ("中科星城营收", "52.09 亿", "2026H1 同比 +44.19%", NAVY),
        ("归母净利润", "1.47 亿", "同比 -46.03%", RED),
        ("负极产能", "35 万吨", "行业第一梯队", SLATE),
        ("人造石墨价格", "2.17—5.27 万", "低端—高端（元/吨）", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么增收不增利", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("量增", "营收同比 +44.19%，销量在涨，产能 35 万吨满负荷运转"),
        ("价减", "低端人造石墨 21,700 元/吨、高端 52,700 元/吨，储能拉低均价"),
        ("原料", "石油焦 1# 4,140 元/吨（-113）、煅烧焦低硫 5,500 元/吨（-100）"),
        ("成本", "石墨化要 2,000 度以上高温，电费占大头，开工不足也照付"),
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
        "价格梯度",
        "人造石墨负极分档报价（元/吨）",
        source="来源：我的钢铁网（2026-12-24、12-25）。",
        punch="低端和高端差两倍多，差在工艺。",
        foot="说明：为企业报价，不同规格、不同客户差异较大。")

    hbars(ax, [
        ("低端", 21700, SLATE),
        ("中端", 29700, NAVY),
        ("高端", 52700, RED),
    ], x_right=0.860, y_top=0.740, step=0.100, bar_h=0.058,
        scale=60000.0, label_size=9.0, value_size=9.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.420, "成本端：石油焦、煅烧焦 12 月小幅下跌，但售价跌得更快",
            fontsize=8.4, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.378, "石油焦 1# 4,140 元/吨（-113）；煅烧焦低硫 5,500 元/吨（-100）；针状焦 6,500 元/吨。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.338, "高端负极要做包覆、二次造粒，用于动力与快充；低端用于储能，拼的是价格。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.305, "储能越放量，低端占比越高，行业均价越往下走。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_价格梯度")


def fig3():
    fig, ax = page(
        "三层账",
        "原料跌、负极薄、电池压",
        source="来源：隆众资讯、我的钢铁网（2026-12）。",
        punch="原料跌的是成本，也是压价的理由。",
        foot="说明：为产业链分工描述，不指向具体企业。")

    columns(ax, [
        ("原料端", NAVY, "在跌",
         "石油焦 1# 4,140\n元/吨（-113）；\n煅烧焦低硫\n5,500 元/吨\n（-100）；针状\n焦 6,500 元/吨；\n包覆沥青 11,500\n元/吨；石墨化\n增碳剂小幅下调。",
         "随行就市", "原料跌，负极才有\n让价空间。"),
        ("负极厂", RED, "薄利",
         "人造石墨低端\n21,700 元、中端\n29,700 元、高端\n52,700 元/吨；\n中科星城营收\n+44%、净利\n-46%；璞泰来销\n量 9.52 万吨、\n净利 +37.58%。",
         "分化", "高端一体化\n才赚钱。"),
        ("电池厂", TEAL, "压价",
         "负极产能充足，\n按月议价；储能\n电芯要便宜、够\n用，拉低均价；\n杉杉又规划 15\n万吨一体化（含\n5 万吨石墨化），\n2028 年建成。",
         "买方市场", "谁有产能，\n谁被压价。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
