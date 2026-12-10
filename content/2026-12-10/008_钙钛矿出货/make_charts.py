# -*- coding: utf-8 -*-
"""《产能 870 万千瓦，真正卖出去的不到八分之一》配套图表

事实口径：
  · 全球钙钛矿中试及量产线累计产能 2026H1 达 8.7GW，中国 5.4GW 占 62%。
  · 2026 年有效出货 200—400MW，有效产能 3—5GW，出货产能比不足 1/8。
  · 大板稳态效率 20.11%，小样品 27.94%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, vbars, flow)


def fig1():
    fig, ax = page(
        "产能与出货",
        "2026 年钙钛矿的四个数",
        source="来源：三个皮匠报告综合整理 2026；CCEDIA 2026-12。",
        punch="十月怀胎，生下来只有一斤。",
        foot="说明：出货预测口径分歧极大，此处采用有效产能与有效出货口径。")

    kpi_row(ax, [
        ("累计产能", "8.7 吉瓦", "2026 上半年，中国占 62%", NAVY),
        ("有效出货", "200—400 兆瓦", "2026 年全年", RED),
        ("出货/产能", "不足 1/8", "有效产能 3—5 吉瓦", SLATE),
        ("大板稳态效率", "20.11%", "小样品为 27.94%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "贯通是一个时间点，出货是一个过程", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("贯通", "设备装好、通电、走通流程、出第一片组件，一个时间点就能完成。"),
        ("爬坡", "良率稳定、批次一致、客户按吉瓦级下单，要时间和数据积累。"),
        ("口径", "26.8% 是量产线值，27.06% 是特定面积稳态值，30% 以上多为实验室值。"),
        ("一句话", "考核指标从「能不能产」，换成了「良率与成本」。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_产能与出货")


def fig2():
    fig, ax = page(
        "四段连乘",
        "一条钙钛矿产线的四个卡点",
        source="来源：CCEDIA 2026-12 工艺链拆解。",
        punch="整线良率不是各段的平均，是四段相乘。",
        foot="说明：文中 0.95 连乘为算术示例，不代表任何产线实测良率。")

    flow(ax, [
        ("涂布或蒸镀", "膜厚与结晶\n定下基调", RED),
        ("激光划线", "精度与死区\n切出子电池", NAVY),
        ("封装", "水汽透过率\n最要命的一关", SLATE),
        ("测试分档", "稳态功率\n比晶硅难标", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "为什么每一段都不能差", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("四段各 95%", "0.95 的四次方约为 81%，整线只剩八成。"),
        ("四段各 98%", "0.98 的四次方约为 92%，才够得上量产门槛。"),
        ("四段各 90%", "0.9 的四次方只有 65.6%，扩张必然失败。"),
        ("一句话", "看一家厂行不行，不看最强的一段，看最弱的一段。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.212, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_四段连乘")


def fig3():
    fig, ax = page(
        "大小板的差距",
        "钙钛矿组件效率（%）",
        source="来源：雪球公开调研纪要整理 2026；三个皮匠报告 2026。",
        punch="放大到两平方米，效率掉近 8 个点。",
        foot="说明：小样品为科研口径，大板为量产考核口径，两者不可混用。")

    vbars(ax, [
        ("小样品", 27.94, SLATE),
        ("1200×2400 大板", 20.11, RED),
    ], x0=0.150, base_y=0.385, max_h=0.275, width=0.150, gap=0.120,
        scale=27.94, label_size=8.6, value_size=13.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "为什么放大就掉效率", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "薄膜均匀性按面积摊：小片子上的膜厚偏差可忽略，放大到两平方米，中间与边缘的膜厚差、结晶差全都放大，而效率对膜厚极其敏感。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_大小板的差距")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
