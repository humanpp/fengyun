# -*- coding: utf-8 -*-
"""《1TB 硬盘涨到 53 美元，AI 把产能订到了 2028 年》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "三个数字",
        "价格、交期、集中度",
        source="来源：三个皮匠报告 2026；虎嗅 2026。",
        punch="不是硬盘变贵了，是硬盘换客户了。",
        foot="说明：价格为大宗交易与渠道报价口径，零售价显著更高。")

    kpi_row(ax, [
        ("1TB 大宗价", "53.5 美元", "连涨四个季度", RED),
        ("交期", "52 周以上", "正常是数周", NAVY),
        ("长约", "签到 2028", "2026 产能售罄", SLATE),
        ("三巨头份额", "95%", "希捷+西数约 90%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "三条线一起紧", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("价格", "1TB 台式机盘大宗价约 53.5 美元；20TB 短单从 3,040 元到 4,823 元。"),
        ("交期", "从数周拉到 52 周以上，散单更长。"),
        ("结构", "西数云端及企业占收入 89%，消费只占 5%。"),
        ("供给", "三家均表示短期不扩产，扩产周期至少两年。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_三个数字")


def fig2():
    fig, ax = page(
        "为什么还是机械盘",
        "存得久、读得少、量又大",
        source="来源：TrendForce 2025—2030 预测；行业公开资料。",
        punch="近线硬盘出货容量年复合增速约 23%，比很多高科技行业高。",
        foot="说明：占比为数据中心存量数据容量的常见口径估算。")

    vbars(ax, [
        ("企业级\n收入占比", 89, RED),
        ("消费级\n收入占比", 5, GRAY),
        ("近线容量\n年增速", 23, NAVY),
    ], x0=0.110, base_y=0.385, max_h=0.275, width=0.120, gap=0.100,
        scale=100.0, label_size=8.2, value_size=12.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "AI 产生的是“冷数据”：要存很久、读得很少、量特别大", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "数据中心 80% 以上的数据容量，至今仍压在机械盘上。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_为什么是机械盘")


def fig3():
    fig, ax = page(
        "产能按顺位分",
        "先长协，再渠道，最后零售",
        source="来源：行业公开信息 2026。",
        punch="不是你的需求变了，是你的顺位变了。",
        foot="说明：顺位为行业通行做法，各厂商具体条款不同。")

    columns(ax, [
        ("第一顺位", TEAL, "云厂商",
         "签长约、量大。\n\n价格可谈、\n付款稳定。\n\n2026 产能\n基本被包完。",
         "结果", "长约锁到\n2027—2028。"),
        ("第二顺位", NAVY, "渠道商",
         "有合约、\n有配比。\n\n价格随行就市，\n供货相对稳定。",
         "结果", "涨价先传到\n渠道报价。"),
        ("最后顺位", RED, "零售散单",
         "量小、无长约。\n\n价格最贵，\n供货最不稳。\n\n消费级只占\n收入 5%。",
         "结果", "体感涨幅\n大于指数。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_产能的排序")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
