# -*- coding: utf-8 -*-
"""《停掉的瓷砖线卖了6380万，账面只值1708万》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "四个数",
        "三条停产线的价格链",
        source="来源：箭牌家居公告（2026-12-23/24）。",
        punch="账面 1,708 万，评估 5,568 万，成交 6,380 万。",
        foot="说明：含税成交价；净利润影响为初步测算、未经审计。")

    kpi_row(ax, [
        ("成交价", "6,380 万元", "含税，三条瓷砖线", NAVY),
        ("账面价值", "1,708 万元", "折旧后净值", SLATE),
        ("评估值", "5,568 万元", "评估增值 3,220 万", TEAL),
        ("预计增利", "3,865 万元", "非经常性损益", RED),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么停产的线还能卖钱", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("设备残值", "窑炉、压机、抛光线、喷墨机，能用的转二手"),
        ("材料回收", "钢结构、电机、电缆、耐火材料，按金属回收"),
        ("买方身份", "受让方为金属回收公司，专门做拆解与再利用"),
        ("时间约定", "付清款项后 160 个日历天内完成拆除清运"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "三层价",
        "同一条线的三个价格（万元）",
        source="来源：箭牌家居公告（2026-12-23）。",
        punch="账面是负担，回收商眼里是资产。",
        foot="说明：为公告披露的账面、评估与成交价。")

    hbars(ax, [
        ("账面价值", 1708, SLATE),
        ("评估价值", 5568, TEAL),
        ("成交价", 6380, NAVY),
        ("预计增利", 3865, RED),
    ], x_right=0.860, y_top=0.740, step=0.076, bar_h=0.058,
        scale=7200, value_fmt="{:,.0f}", label_size=8.2, value_size=8.6)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.417, "抵掉一半亏损", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    rows = [
        ("前三季", "营收 39.78 亿元（-11.04%），归母净亏 7,360.33 万元"),
        ("这笔交易", "预计增利 3,864.53 万元，约占前三季亏损的 52%"),
        ("去年全年", "2025 年营收 64.74 亿元，归母净利 4,578.42 万元"),
    ]
    y = 0.372
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.6, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.036

    save(fig, "图2_三层价")


def fig3():
    fig, ax = page(
        "三层账",
        "一家公司、一个产区、一个行业",
        source="来源：箭牌家居公告与财报、陶业时讯（2026-12）。",
        punch="先是停窑，后是卖线，再往后是关厂。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("公司", NAVY, "卖线补利润",
         "三条瓷砖线 2026\n年 9 月停产，12\n月以 6,380 万元卖\n出；预计增利\n3,864.53 万元；主\n业为卫生陶瓷\n45.63%、五金\n31.27%、浴室家具\n11.93%。",
         "变现", "停产线从负担\n变资产。"),
        ("产区", RED, "停窑过冬",
         "12 月 22 日报道：\n广东多家陶企 12\n月初陆续停窑，部\n分开窑率三四成；\n9 月低点约三成；\n北方超八成甚至九\n成窑炉提前熄火。",
         "过冬", "窑火先熄，再\n谈明年。"),
        ("行业", TEAL, "缩量出清",
         "行业口径市场容量\n约 40 亿平方米；\n斯米克陈前称未来\n总产量或降至 30\n亿平方米、还有近\n25% 下滑空间；公\n司 2025 年净利率\n不足 1%。",
         "退场", "行业在缩，线\n在退。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
