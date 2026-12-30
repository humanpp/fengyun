# -*- coding: utf-8 -*-
"""《一盏吸顶灯只赚几块钱，全球一半的灯是中山造的》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "全球一半的灯，几块钱的利润",
        source="来源：中国商报（2026-12-21）、古镇灯饰传媒、中国照明电器协会。",
        punch="产业集群把配套做到极致，也把利润压到极致。",
        foot="说明：一盏灯利润、运费占比为作坊个案口径。")

    kpi_row(ax, [
        ("古镇灯饰企业", "2 万余家", "经营主体 3 万多家", NAVY),
        ("全球市场份额", "约 50%", "产品销往 130 多国", SLATE),
        ("一盏灯利润", "几块钱", "作坊个案口径", RED),
        ("运费占成本", "约三分之一", "一盏灯的运费", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么全球第一，却赚不到钱", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("配套", "光源、芯片、驱动、算法、传感器五环节齐备，配件街上就能买齐"),
        ("同质", "作坊上千家，款式容易被仿，客户问三家就压价"),
        ("运费", "一盏灯运费近成本三分之一，退货一箱，几天白干"),
        ("质量", "个别灯配城、门市仍有“三无”产品，广东 31 家次企业召回 4,325 件"),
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
        "出口回暖",
        "全国照明产品月度出口额（亿美元）",
        source="来源：中国照明电器协会（2026-12）、古镇镇公开数据。",
        punch="出口在涨，利润没涨。",
        foot="说明：为中国照明电器协会口径，含照明产品全品类。")

    vbars(ax, [
        ("9 月", 46, NAVY),
        ("10 月", 38, TEAL),
    ], x0=0.210, base_y=0.385, max_h=0.275, width=0.240, gap=0.190,
        scale=55.0, label_size=9.4, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "1—10 月累计约 416 亿美元、同比 +1%；9 月同比 +26%、10 月 +17%",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "古镇：近五年进出口总额年均 +14.4%；2025 年跨境电商平台出口额 +58%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_出口回暖")


def fig3():
    fig, ax = page(
        "三层账",
        "一盏灯的钱，被谁赚走了",
        source="来源：中国商报、中国质量报、中国照明电器协会（2026-12）。",
        punch="“灯”的钱，大部分不在造灯的人手里。",
        foot="说明：为产业链分工描述，不指向具体企业。")

    columns(ax, [
        ("作坊与工厂", NAVY, "薄利",
         "一盏吸顶灯利润\n几块钱；六个人\n一天出几百套；\n电商订单占一半、\n一天发两百多\n单；配件在街上\n配齐，同行压价\n厉害；最怕客户\n退货，运费包装\n都亏。",
         "制造", "赚的是组装\n和发货的钱。"),
        ("品牌与渠道", RED, "拿溢价",
         "同样一盏灯，工\n厂出厂几十元，\n贴品牌、进卖场\n或电商平台，终\n端价翻几倍；工\n厂赚加工费，品\n牌赚溢价；跨境\n平台还要抽佣、\n投流，利润再薄\n一层。",
         "溢价", "谁离消费者近，\n谁拿得多。"),
        ("认证与运费", TEAL, "吃掉利润",
         "出口欧盟、北美\n要过安全、电磁\n兼容、能效认证；\n一盏灯运费近成\n本三分之一；\n2026 年广东督\n促 31 家次企业\n召回 53 批次、\n4,325 件产品。",
         "门槛", "认证和运费，\n小厂摊不起。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
