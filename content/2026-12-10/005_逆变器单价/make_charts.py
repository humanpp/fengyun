# -*- coding: utf-8 -*-
"""《光伏组件跌到六毛，逆变器单价翻了 5.7 倍》配套图表

事实口径：
  · 2026 1—10 月逆变器出口 97.6 亿美元，数量 4571.03 万台 +11.28%，均价 213.54 美元 +18.31%。
  · 2015 年均价 37.29 美元，十年约 5.7 倍；欧洲占 40.38%，北美 2.66%。
  · 组件：集中式 TOPCon 0.690 元/瓦，低效库存接近 0.6 元/瓦。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "两组数",
        "2026 年 1—10 月逆变器出口的四个数",
        source="来源：海关总署口径，经国际太阳能光伏网整理、YIY 2026-12-01 引述。",
        punch="不到一成的货，拿走接近四成的钱。",
        foot="说明：均价为海关口径的算术均价，受产品结构影响极大。")

    kpi_row(ax, [
        ("出口金额", "97.6 亿美元", "同比 +18.31%", NAVY),
        ("出口数量", "4571 万台", "同比 +11.28%", SLATE),
        ("平均单价", "213.5 美元", "2015 年为 37.29 美元", RED),
        ("欧洲占比", "40.38%", "39.42 亿美元", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "钱为什么跑到了高单价市场", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("结构", "小功率离网机占比收缩，大功率组串与构网变流器成主力。"),
        ("集中", "均价超 500 美元的 87 个市场，10.72% 的数量贡献 37.27% 金额。"),
        ("对照", "组件集中式 TOPCon 报 0.690 元/瓦，低效库存接近 0.6 元。"),
        ("一句话", "金额增速跑在数量增速前面，只有一个解释：卖的东西变贵了。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_两组数")


def fig2():
    fig, ax = page(
        "五个市场，五种生意",
        "2026 年 1—10 月中国逆变器出口均价（美元/台）",
        source="来源：海关总署口径，经国际太阳能光伏网整理 2026-12。",
        punch="均价差 16 倍，差在产品定义上，不在制造成本上。",
        foot="说明：均价为算术均价，同一市场内不同品类差异很大。")

    hbars(ax, [
        ("沙特", 1258.9, RED),
        ("澳大利亚", 761.1, NAVY),
        ("荷兰", 703.7, TEAL),
        ("北美", 86.4, SLATE),
        ("非洲", 75.3, GRAY),
    ], x_right=0.800, y_top=0.770, step=0.062, bar_h=0.050,
        value_fmt="{:.1f}", label_size=8.6, value_size=9.4, scale=1258.9)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "高单价市场买的是能力，不是功率", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("沙特", "均价 1258.9 美元，金额 +55.6%，数量 -8.2%，典型减量增值。"),
        ("澳洲与欧洲", "均价 700 美元上下，买的是构网与整舱安全认证。"),
        ("非洲", "均价 75.3 美元但采购超 1100 万台，买的是「有电用」。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_五个市场均价")


def fig3():
    fig, ax = page(
        "两种生意",
        "组件与逆变器，差在三条",
        source="来源：SMM 光伏视界 2026-12-07；海关总署口径 2026-12。",
        punch="附庸件的价由别人定，枢纽的价由自己定。",
        foot="说明：毛利率与价格弹性为行业通行判断，企业间差异较大。")

    columns(ax, [
        ("标准品", SLATE, "光伏组件",
         "同功率同尺寸同质保\n业主分不出 A 厂 B 厂\n产线可买工艺可学\n买家是少数大业主\n招标采购价低者得",
         "价格由边际产能决定", "技术进步越快\n价格跌得越快"),
        ("系统能力", RED, "逆变器",
         "构网等级要认证\n人工短路试验要实证\n本地服务网络要建\n卖的是并网资格\n后面还跟储能与运维",
         "价格由门槛决定", "证书与实证\n都不能复制"),
    ], y=0.250, x0=0.045, gap=0.030, w=0.440)

    save(fig, "图3_两种生意")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
