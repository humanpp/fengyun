# -*- coding: utf-8 -*-
"""《造车的芯片要等 70 周，因为 AI 把老产线占满了》配套图表

事实口径：
  · 机柜功率 12kW → 132kW → 800V 目标 600kW—1MW，三年约 25 倍。
  · 8 英寸利用率：中芯 95.8%、华虹 109.5%、世界先进 90—95%。
  · 交期：TI 最长超 70 周、Xilinx 52 周、Renesas 超 50 周。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "一个机柜的功率，三年涨了 25 倍",
        "从传统服务器到 800V 高压直流架构",
        source="来源：行业行情汇总 2026-12。",
        punch="一台 8 卡 AI 服务器，光管电的部分就值 1000 多美元。",
        foot="说明：机柜功率为设计口径，实际运行功率随负载变化。")

    flow(ax, [
        ("传统服务器", "约 12 千瓦\n风扇散热", GRAY),
        ("主流 AI 机柜", "约 132 千瓦\n液冷起步", NAVY),
        ("800V 目标", "600 千瓦\n至 1 兆瓦", RED),
    ], y=0.620, x0=0.045, w=0.287, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "功率上去，管电的器件就成倍增加", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("72 颗 GPU 机柜", "电源供应与电源管理器件用量可达 1.6 万余个。"),
        ("8 卡 AI 服务器", "电源管理物料从约 80 美元升到 1000 美元以上。"),
        ("增幅", "超过 12 倍，是所有零部件里涨得最猛的一块。"),
        ("这些器件建在", "BCD 工艺上，锁在 8 英寸与 90 纳米。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_功率怎么涨")


def fig2():
    fig, ax = page(
        "8 英寸已经打满了",
        "2026 年三季度产能利用率（%）",
        source="来源：行业公开数据，经辰芯伟业 2026-12 汇总。",
        punch="109.5% 不是满产，是在透支设备寿命。",
        foot="说明：世界先进为 2026 年末预测区间中值。")

    hbars(ax, [
        ("中芯国际 8 英寸", 95.8, NAVY),
        ("华虹公司", 109.5, RED),
        ("世界先进", 92.5, TEAL),
        ("韩国头部厂商", 100.0, SLATE),
    ], x_right=0.800, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{}%", label_size=8.8, value_size=10.0, scale=110.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "价格已经跟上了", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("8 英寸 BCD", "中芯国际、世界先进平台价上调约 10%。"),
        ("逻辑代工", "力积电 8 英寸与 12 英寸同步上调 10%—15%。"),
        ("涨的是平台", "所有用这个平台流片的客户一起涨，不分行业。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.186, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_产能打满")


def fig3():
    fig, ax = page(
        "交期排到了 70 周",
        "主要芯片品类的交货周期（周）",
        source="来源：芯闻道行业监测 2026-12。",
        punch="70 周是一年零四个半月，比一款车的设计周期还长。",
        foot="说明：取分销渠道反馈的最长交期，不同料号差异极大。")

    hbars(ax, [
        ("TI 电源管理", 70, RED),
        ("Xilinx FPGA", 52, NAVY),
        ("Silicon Labs", 52, SLATE),
        ("Renesas MCU", 50, TEAL),
        ("ADI 模拟芯片", 48, GRAY),
    ], x_right=0.820, y_top=0.770, step=0.062, bar_h=0.050,
        value_fmt="{} 周", label_size=8.6, value_size=9.2, scale=70.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "排产的三层优先级", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("第一层", "AI 与数据中心：量大、价高、签长约，优先保供。"),
        ("第二层", "车规与工业：认证周期长，一旦进去就稳定。"),
        ("第三层", "消费类：价格敏感、可替换，缺货时先掉队。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_交期排行")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
