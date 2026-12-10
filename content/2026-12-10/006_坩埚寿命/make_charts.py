# -*- coding: utf-8 -*-
"""《坩埚寿命多了 30 小时，价格跌到了成本线》配套图表

事实口径：
  · 2026H1 国内硅片产量 293GW，同比 -7.3%。
  · 坩埚替换周期由 120 小时延长至 150 小时以上。
  · 33 寸坩埚 5200—5500 元/支；某企业光伏热场部件毛利率 -122.63%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, vbars)


def fig1():
    fig, ax = page(
        "一个负毛利率",
        "一只坩埚的四个数",
        source="来源：SMM 光伏视界 2026-12；中国光伏行业协会；公司 2026 年半年报。",
        punch="不是被同行打下来的，是被两件事一起压下来的。",
        foot="说明：负毛利主要来自固定成本摊薄不足，不等同于现金流失血。")

    kpi_row(ax, [
        ("33 寸坩埚报价", "5200 元", "12 月上旬，区间下限", NAVY),
        ("硅片产量", "293GW", "2026 上半年，同比 -7.3%", SLATE),
        ("坩埚寿命", "150 小时", "由 120 小时延长而来", TEAL),
        ("光伏热场毛利", "-122.63%", "某企业 2026 半年报", RED),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "收入与成本，倒过来了", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("收入", "光伏热场系统部件 4063 万元。"),
        ("成本", "9045.6 万元，比收入多出一倍多。"),
        ("差额", "很大一块是不管开不开工都要计提的折旧。"),
        ("一句话", "负毛利不是卖得便宜，是固定成本摊不下去。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_一个负毛利率")


def fig2():
    fig, ax = page(
        "三十小时",
        "一只坩埚的替换周期（小时）",
        source="来源：全球及中国石英坩埚市场发展洞察分析报告 2026。",
        punch="多 30 小时，等于全行业凭空多出四分之一的坩埚产能。",
        foot="说明：为行业通行口径，不同硅片厂与炉型差异较大。")

    vbars(ax, [
        ("原替换周期", 120, SLATE),
        ("新替换周期", 150, RED),
    ], x0=0.160, base_y=0.385, max_h=0.275, width=0.140, gap=0.120,
        scale=150.0, label_size=9.0, value_size=13.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "为什么这件事比对手扩产更狠", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "对手扩产你能看见，技术进步你看不见——它藏在客户的工艺参数里，等你在财报上发现，已经发生了两年。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三十小时")


def fig3():
    fig, ax = page(
        "三把刀",
        "同时压在一只坩埚上",
        source="来源：中国光伏行业协会；SMM 光伏视界 2026-12；公司定期报告。",
        punch="上游不等于安全，前提是它能被替代、也能被省掉。",
        foot="说明：三项影响为方向性判断，具体幅度因企业与产品而异。")

    columns(ax, [
        ("需求端", RED, "硅片减产",
         "2026 上半年\n国内硅片产量 293GW\n同比下降 7.3%\n坩埚按硅片产量\n等比例消耗",
         "减的是总量", "装机不动\n坩埚就没单"),
        ("产品端", NAVY, "寿命延长",
         "替换周期从 120 小时\n拉到 150 小时以上\n同样产量少用 25%\n耗材产能\n凭空多出四分之一",
         "减的是用量", "技术进步\n自己消灭需求"),
        ("价格端", TEAL, "砂价僵持",
         "内层砂 4.0—4.6 万/吨\n砂企开工在降\n库存在高位\n但不愿再让价",
         "上游不让价", "坩埚夹在\n中间两头挤"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三把刀")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
