# -*- coding: utf-8 -*-
"""《每单 7 分钱的保险，为什么让外卖贵了一块》配套图表

事实口径（人社部试点部署；国信/摩根大通测算经媒体整理；中央社 2026-12-03）：
  · 即时配送每单 0.07 元；日均 1.1 亿单 → 年约 280 亿元。
  · 成都武侯：月缴 902.2 元，美团补贴 451.1 元。
  · 台湾外送专法：平台成本 +28%、消费者费用 +10%、订单量 -11%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "7 分钱，怎么变成 280 亿",
        "即时配送职业伤害保障的行业账",
        source="来源：人社部试点部署；按日均 1.1 亿单估算，经媒体报道。",
        punch="任何「每单几分钱」的成本，都会被单量放大成百亿级。",
        foot="说明：280 亿元为按日均 1.1 亿单估算的行业口径，非官方统计。")

    kpi_row(ax, [
        ("即时配送每单", "0.07元", "平台缴纳，骑手不出", RED),
        ("行业日均单量", "1.1亿", "单，全行业口径", NAVY),
        ("年新增成本", "280亿", "元，全行业估算", SLATE),
    ], x0=0.045, y=0.590, w_each=0.270, h=0.150, gap=0.030)

    card(ax, 0.045, 0.320, 0.900, 0.195, LIGHT, face="white")
    ax.text(0.068, 0.482, "0.07 × 1.1 亿 × 365 ≈ 280 亿", fontsize=8.6,
            color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.464, 0.464], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.424, "同城货运每单 0.18 元、出行每单 0.01 元，按单缴纳、每单必保。",
            fontsize=8.0, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "这只是工伤一项——养老和医保才是大头。",
            fontsize=7.9, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_七分钱")


def fig2():
    fig, ax = page(
        "一单 1 块钱，是 7 分钱的 14 倍",
        "把月缴社保摊到每一单",
        source="来源：中国就业网 2026-12-03；按日均 30 单的算术推算。",
        punch="真正贵的不是那 7 分钱，是每月近千元的社保。",
        foot="说明：为算术推算，非平台实际成本，不同城市与骑手差异很大。")

    flow(ax, [
        ("月缴 902.2 元", "灵活就业参保\n最低档", SLATE),
        ("补贴 451.1 元", "个人负担\n降一半", NAVY),
        ("日均约 30 单", "一年约\n1.1 万单", TEAL),
        ("每单约 1 元", "是 7 分钱的\n14 倍", RED),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "为什么「密度」是关键", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("一次多单", "高密度区域骑手一趟送 3—5 单，单均成本被摊薄。"),
        ("成本差", "美团单均履约约 6.5 元，竞品约 6.9 元，差的正是密度。"),
        ("反向循环", "单量少 → 带不了几单 → 单均上升 → 价格上调 → 单量更少。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.166, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_成本怎么摊")


def fig3():
    fig, ax = page(
        "成本转移的三个出口",
        "价格、时效、单量",
        source="来源：Uber Eats 公布数据，经中央社 2026-12-03 报道；机构测算。",
        punch="成本不会消失，只会转移到某个地方。",
        foot="说明：台湾地区法规内容与成本结构同大陆不同，仅作机制参照。")

    columns(ax, [
        ("出口一", RED, "涨价",
         "· 每单多 1—2 元\n"
         "· 消费者直接有感\n"
         "· 最难，也最直接",
         "参照", "台湾样本\n每单费用 +10%"),
        ("出口二", NAVY, "降时效",
         "· 叠单减少\n"
         "· 一趟少送几单\n"
         "· 等餐时间变长",
         "参照", "每千单多跑\n约 640 公里"),
        ("出口三", TEAL, "减单量",
         "· 补贴退坡\n"
         "· 低价单消失\n"
         "· 部分需求退出",
         "参照", "台湾样本\n订单量 -11%"),
    ], y=0.355, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三个出口")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
