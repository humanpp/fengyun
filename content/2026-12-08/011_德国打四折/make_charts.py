# -*- coding: utf-8 -*-
"""《在德国打四折卖车，比亚迪还要买一座旧工厂》配套图表

事实口径：
  · 海豹 6 旅行版 49990 → 30490 欧元，叠加补贴 25990 欧元；帕萨特 PHEV 58790 欧元。
  · 汉巴赫工厂三班倒年产能 14 万辆，计划 2027 年底投产。
  · 吉利 1—11 月出口 101.2 万辆，11 月出口占比 34.4%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "德国市场上，价差有多大",
        "同级车型价格对比（欧元）",
        source="来源：网上车市 2026-12；路透社报道。",
        punch="一台中国车 25990 欧，一台德国车 58790 欧。",
        foot="说明：比亚迪为黑五促销价并叠加补贴，大众为起售价，配置不完全对等。")

    hbars(ax, [
        ("大众帕萨特 PHEV", 58790, NAVY),
        ("海豹 6 旅行版原价", 49990, SLATE),
        ("黑五促销价", 30490, RED),
        ("叠加补贴后", 25990, TEAL),
    ], x_right=0.800, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{:,.0f}", label_size=8.6, value_size=9.8, scale=58790)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "打折打的是「定价空间」", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("定价本就高", "欧洲售价要覆盖关税、运费、认证、渠道与售后。"),
        ("折扣不是亏本", "是从高位回调，不是从低价再降。"),
        ("选在黑五", "所有人都在打折时降，不伤价格锚。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_德国价格")


def fig2():
    fig, ax = page(
        "出口已经成了主战场",
        "2026 年 1—11 月中国车企出海数据",
        source="来源：吉利公告 2026-12-01；奇瑞集团快报。",
        punch="每卖出三辆吉利，就有一辆发往海外。",
        foot="说明：出口占比按当月出口量除以当月总销量计算。")

    kpi_row(ax, [
        ("吉利累计出口", "101.2 万辆", "同比约 +166%", RED),
        ("11 月出口占比", "34.4%", "去年 13.6%", NAVY),
        ("新能源占出口", "75%", "同比 +411%", TEAL),
        ("奇瑞累计出口", "193.6 万辆", "全年冲 200 万", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "出海的重心变了", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("十年前", "卖的是廉价燃油车，主打性价比，市场在亚非拉。"),
        ("现在", "卖的是新能源，主打技术与配置，市场在欧洲中东拉美。"),
        ("变化", "从「更便宜」变成「更值」，这才有溢价空间。"),
        ("落地", "13 座海外工厂、122 个国家、近 2600 个网点。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.146, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图2_出口数据")


def fig3():
    fig, ax = page(
        "出海的三级台阶",
        "从卖产品到换身份",
        source="来源：行业公开资料汇总，2026-12。",
        punch="占到全球两三成份额时，只靠出口维持不住。",
        foot="说明：家电与光伏的本地化进程早于汽车，路径可作参照。")

    columns(ax, [
        ("第一阶段", GRAY, "产品出海",
         "· 国内造好装船运出\n"
         "· 靠价格优势\n"
         "· 运费关税吃利润\n"
         "· 加税就被动\n"
         "· 天花板最低",
         "瓶颈", "成本压不动\n政策一变\n就没有退路"),
        ("第二阶段", NAVY, "渠道出海",
         "· 建销售与售后网络\n"
         "· 开始有品牌溢价\n"
         "· 产能仍在国内\n"
         "· 交付周期两三个月\n"
         "· 产品难做本地适配",
         "瓶颈", "交付慢\n转化率低\n改款跟不上"),
        ("第三阶段", RED, "产能出海",
         "· 海外建厂本地生产\n"
         "· 本地配套与雇佣\n"
         "· 规避关税与合规成本\n"
         "· 交付缩到四周内\n"
         "· 能做本地小改款",
         "落点", "汉巴赫 14 万辆\n三班倒\n2027 年底投产"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_出海三阶段")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
