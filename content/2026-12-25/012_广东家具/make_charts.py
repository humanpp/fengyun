# -*- coding: utf-8 -*-
"""《一年17家广东家具厂破产，出口还在涨为什么撑不住》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns)


def fig1():
    fig, ax = page(
        "四个数",
        "订单在，现金不在",
        source="来源：公开报道、破产重整案件信息网、海关总署（2026-12-08）。",
        punch="出口在涨，破产也在发生。",
        foot="说明：企业名单来自公开报道与破产重整案件信息网。")

    kpi_row(ax, [
        ("进入破产程序", "17 家", "2026 年以来广东家具企业", RED),
        ("森源蒙玛职工债权", "1,850.64 万", "曾服务瑞吉、洲际、四季", NAVY),
        ("家具出口（1—11月）", "611.94 亿美元", "同比 +6.9%", SLATE),
        ("定制家居新注册", "-34.8%", "1—11 月新增 3,500 余家", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么有订单还会倒", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("项目制", "酒店家具金额大、定制化高、周期按年算，先垫料、垫工、垫产能"),
        ("回款慢", "项目延期或甲方资金紧张，回款一拖再拖，现金流先断"),
        ("分散", "高端酒店家具前十大品牌市占率不足 30%、前五不足 20%"),
        ("薄利", "浙江家具 1—10 月营收 +1.5%、利润 -56.6%，亏损面 42.0%"),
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
        "两本账",
        "出口在涨，利润在降",
        source="来源：海关总署（2026-12-08）、浙江省家具行业协会（2026-12）。",
        punch="货卖出去了，钱没回来。",
        foot="说明：出口为海关总署口径；浙江为规模以上企业口径。")

    kpi_row(ax, [
        ("家具出口 1—11 月", "611.94 亿美元", "同比 +6.9%", NAVY),
        ("浙江家具营收", "998.19 亿元", "1—10 月，同比 +1.5%", SLATE),
        ("浙江家具利润", "17.37 亿元", "同比 -56.6%", RED),
        ("浙江亏损面", "42.0%", "亏损企业 506 家", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "增收不增利：四个数字的错位", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("产量", "浙江 1—10 月规上家具产量 2.50 亿件、同比 +5.5%"),
        ("库存", "产成品库存同比 +21.6%，应收账款 +6.8%，都快于营收增速"),
        ("出口", "浙江出口交货值 367.11 亿元、-0.4%，降幅收窄，10 月 +1.9%"),
        ("门店", "欧派 2025 年净减门店 468 家；定制家居新注册企业 -34.8%"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_两本账")


def fig3():
    fig, ax = page(
        "三层账",
        "家具三条路，都卡在账期上",
        source="来源：公开报道、海关总署、浙江省家具行业协会（2026-12）。",
        punch="订单可以等，现金流等不了。",
        foot="说明：为产业链分工描述，不指向具体企业。")

    columns(ax, [
        ("工程单", RED, "垫资",
         "酒店家具项目金额\n大、定制化高、\n周期按年算；先\n垫料、垫工、垫\n产能，验收后再\n结算；项目延期\n或甲方资金紧张，\n回款一拖再拖，\n现金流先断。",
         "回款", "能接高端订单，\n不等于能扛账期。"),
        ("出口单", NAVY, "有量",
         "1—11 月家具出口\n611.94 亿美元、\n同比 +6.9%；广\n东 1—2 月出口\n+45.35%；但海\n外认证、环保、\n关税门槛高，海\n运与汇率吃掉\n利润，账期也不\n短。",
         "薄利", "涨的是额，\n不是利。"),
        ("零售定制", TEAL, "收缩",
         "欧派 2025 年净减\n门店 468 家；前\n11 月新增定制\n家居企业 3,500\n余家、-34.8%；\n存量注册 6.64\n万家、在业 4.49\n万家；新房交付\n减少、翻新客单\n价低。",
         "退潮", "门店成本高，\n加盟商先撑\n不住。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
