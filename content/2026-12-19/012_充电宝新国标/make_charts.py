# -*- coding: utf-8 -*-
"""《充电宝新国标多花 10 块钱，60 块的充电宝以后没了》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "新国标的四个数",
        "2026 年充电宝的强制升级",
        source="来源：深圳新闻网、南方+（2026）、赣锋锂业测算。",
        punch="门槛之后，谁有电芯谁赚钱。",
        foot="说明：成本为产业链口径，价格为媒体与电商统计。")

    kpi_row(ax, [
        ("合规成本", "10元/颗", "电芯与材料升级推动", RED),
        ("过渡期截止", "2027年", "3 月 31 日之后旧证停售", NAVY),
        ("首批证书", "32张", "2026 年 5 月新版规则落地", TEAL),
        ("珠三角份额", "60%", "全球消费电子电池供应", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么充电宝会变贵", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("针刺", "钢针刺穿满电电芯，要求不起火、不爆炸"),
        ("析锂", "循环老化后的电芯也要检测，不只看新电池"),
        ("溯源", "本体标注安全使用年限、唯一编码、故障日志"),
        ("价格", "旧国标 60—80 元，新国标 100 元以上"),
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
        "价格带",
        "60 元的时代结束了",
        source="来源：网易、南方+、央视网（2026-12）。",
        punch="10 元成本，压在 60 元的商品上就是 17%。",
        foot="说明：电商与媒体统计口径，单位元；不同品牌、容量差异较大。")

    vbars(ax, [
        ("旧国标最低\n（元）", 60, SLATE),
        ("新国标最低\n（元）", 110, NAVY),
        ("2 万毫安主流\n（元）", 250, RED),
    ], x0=0.120, base_y=0.385, max_h=0.275, width=0.130, gap=0.115,
        scale=280.0, label_size=8.0, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "同款旧国标卖 70—80 元，新国标报到 100 元以上，涨幅 20% 起步", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "三根条为终端零售价区间代表值，柱高按 280 归一。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三个价")


def fig3():
    fig, ax = page(
        "三类玩家",
        "谁留下，谁出局",
        source="来源：公开报道与行业资料整理。",
        punch="行业低价内卷，大概率就此收场。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("电芯厂", NAVY, "拿到入场券",
         "首批 4 家认证\n\n全在珠三角。\n\n欣旺达、赣锋、\n\n亿纬、ATL。\n\n比克、亿纬的\n\n21700 电芯先过。",
         "位置", "电芯过关，\n才谈得上卖。"),
        ("品牌厂", RED, "换线涨本",
         "安克 3 款已过\n新版 3C。\n\n绿联争取\n\n2027 年 4 月前。\n\n倍思 2027 年 1 月\n\n全线切换。",
         "动作", "换线、涨本，\n接受现实。"),
        ("白牌厂", TEAL, "被清退",
         "低价电芯\n买不到。\n\n认证费\n\n付不起。\n\n60 元以下的货，\n\n明年起\n\n不许再卖。",
         "结局", "低价走量，\n走到头了。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三类玩家")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
