# -*- coding: utf-8 -*-
"""《今年全球买芯片设备1820亿美元，中国还是最大买家》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "设备是最靠前的体温计",
        source="来源：SEMI（2026-12）、财联社（2026-12-24）、同花顺（2026-12-24）。",
        punch="全球设备卖 1,820 亿美元，中国是最大买家。",
        foot="说明：设备销售额为 SEMI 预测，产能利用率为公司财报口径。")

    kpi_row(ax, [
        ("2026 全球设备销售额", "1,820 亿美元", "同比 +35.1%", NAVY),
        ("2028 预测", "2,790 亿美元", "SEMI 预测", SLATE),
        ("中芯国际产能利用率", "97.3%", "三季度", RED),
        ("华虹宏力产能利用率", "102.9%", "三季度，超负荷", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么设备卖得这么好", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("扩产", "先进制程、存储、先进封装都在买设备"),
        ("满载", "中芯 97.3%、华虹宏力 102.9%，订单排到产能之外"),
        ("涨价", "中芯国际部分产能涨价约 10%"),
        ("交期长", "海外设备交付周期 12—18 个月，国产验证要 1—2 年"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "国产化率",
        "分环节看，差距在哪（%）",
        source="来源：集微网等行业统计（转引自研究报告，2025—2026 口径）。",
        punch="去胶八成，光刻不足 1%：国产化不是一条直线。",
        foot="说明：为行业统计口径，不同机构差异较大，仅作区间参考。")

    vbars(ax, [
        ("去胶", 80, NAVY),
        ("刻蚀", 60, TEAL),
        ("CMP", 35, RED),
        ("薄膜", 28, SLATE),
        ("光刻", 1, GRAY),
    ], x0=0.060, base_y=0.385, max_h=0.275, width=0.140, gap=0.045,
        scale=95.0, label_size=7.8, value_size=9.6, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "整体国产化率：保有量口径约 35%、新购金额口径约 23%、招标口径约 55%",
            fontsize=8.4, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "清洗 50%—60%、热处理 30%—40%、离子注入不足 20%、量检测与涂胶显影不足 10%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_国产化率")


def fig3():
    fig, ax = page(
        "三层账",
        "谁在买，谁在补，谁在卖",
        source="来源：SEMI、界面新闻、同花顺（2026-12）。",
        punch="从最大买家到最强卖家，中间是那条验证线。",
        foot="说明：为产业结构描述，不指向具体企业。")

    columns(ax, [
        ("晶圆厂", NAVY, "买设备",
         "中芯三季度产能利\n用率 97.3%、华虹\n宏力 102.9%；部分\n产能涨价约 10%；\n11 月国内晶圆设备\n进口 37 亿美元、\n同比 +52%；海外\n交期 12—18 个月。",
         "满载", "买不到设备，就\n扩不出产能。"),
        ("国产设备厂", RED, "补拼图",
         "中微筹划收购杭州\n众硅（12 英寸 CMP）；\n华海清科 CMP 累\n计出机超 800 台；\n中微刻蚀占营收\n75.67%；国内前道\n设备供应商 202 家\n（全球 423 家）。",
         "补链", "从单点设备走\n向平台。"),
        ("卡点", TEAL, "还在磨",
         "CMP 国产化率约\n20%；量检测、涂胶\n显影不足 10%；光\n刻不足 1%；设备验\n证周期 1—2 年；招\n标看近 3 年 12\n英寸设备销售业绩。",
         "爬坡", "进不了第一条\n线，就没有第\n二条。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
