# -*- coding: utf-8 -*-
"""《内存贵到旗舰芯片退回上代，新一代内存只有一款手机敢用》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "新内存的第一年：只有一款手机赶上",
        source="来源：快科技 / SamMobile（2026-12-23）、长鑫科技公开信息、TrendForce。",
        punch="不是做不出来，是用不起。",
        foot="说明：带宽提升为厂商内部测试口径；机型号为公开在售信息。")

    kpi_row(ax, [
        ("长鑫 LPDDR6", "12,800", "兆比特/秒，峰值传输", NAVY),
        ("峰值带宽提升", "+60%", "对比 LPDDR5X，内部测试", TEAL),
        ("在售搭载机型", "1 款", "小米 18 Fold", RED),
        ("手机内存涨幅", "近 4 倍", "小米卢伟冰口径", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "旗舰为什么退回上一代", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("三星", "Exynos 2700 只支持 LPDDR5X，Galaxy S27 无缘新内存"),
        ("高通", "第七代骁龙 8 至尊版工程样片取消 LPDDR6，带宽降 25%"),
        ("联发科", "天玑 9600 Pro 已支持，但手机厂因成本仍选上代"),
        ("三星排期", "手机端 LPDDR6 预计 2027 年底才推出"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "两代速率",
        "峰值上去了，搭配速率没动",
        source="来源：长鑫科技公开信息（2026-09-07）。",
        punch="纸面峰值 12,800，整机实际还是 10,667。",
        foot="说明：单位兆比特/秒；LPDDR6 与 SoC 搭配速率为 10,667。")

    vbars(ax, [
        ("LPDDR5X\n上一代", 10667, TEAL),
        ("LPDDR6\n第一代峰值", 12800, NAVY),
    ], x0=0.190, base_y=0.385, max_h=0.275, width=0.220, gap=0.190,
        scale=14000.0, label_size=8.6, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "第一代 LPDDR6：峰值 12,800，与手机芯片搭配 10,667 兆比特/秒",
            fontsize=8.4, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "更高的峰值要等平台、内存控制器与整机验证一起跟上；现阶段消费者能感知的带宽差距有限。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_两代速率")


def fig3():
    fig, ax = page(
        "三层账",
        "谁先上车，谁在等",
        source="来源：公开报道与公司公开信息整理（2026-12）。",
        punch="产能只有这么多，首发只能先给一家。",
        foot="说明：为产业链位置描述，不指向具体企业。")

    columns(ax, [
        ("长鑫 国产内存", NAVY, "拿到首发",
         "LPDDR6 已量产商\n用，9 月首发小米\n18 Fold；峰值速\n率 12,800 兆比特\n每秒；全球第四大\n内存厂、份额\n7.67%；月产能\n28—30 万片。",
         "首发", "从能用，到大家\n都用，还差产能。"),
        ("三星 海力士", RED, "守服务器",
         "三星手机端\nLPDDR6 预计 2027\n年底才推出；先进\n产能优先给服务器\n与高带宽内存；海\n力士已量产\nLPDDR6，进入小\n米二供。",
         "排队", "手机排在了服务\n器后面。"),
        ("手机厂", TEAL, "算成本",
         "上一代内存还在涨\n价；小米 18 涨\n1,000 元、卢伟冰\n称内存成本涨近 4\n倍；红米涨 200 元；\n旗舰芯片退回\nLPDDR5X。",
         "克制", "晚一代上车，可\n能更划算。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
