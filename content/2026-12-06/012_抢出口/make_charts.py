# -*- coding: utf-8 -*-
"""《储能出口涨 94%，12 月排产却掉了 17.6%》配套图表

事实口径：
  · 10 月储能电池出口同比 +94.4%；2026 上半年海外签约 298GWh 同比 +83%。
  · 12 月中国锂电总排产约 266GWh 环比 -17.6%；2027Q1 预期环比 -20%—-25%。
  · 出口退税 2027-01-01 取消；消费税 2027-09-01 起由 2% 提至 4%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "一条曲线的两端",
        "出口、签约与排产（同比 / 环比，%）",
        source="来源：海关数据；CNESA；行业调研，2026-12。",
        punch="抢在窗口关闭前把明年的货发走。",
        foot="说明：出口与签约为同比，排产为环比，口径不同。")

    hbars(ax, [
        ("10 月储能出口", 94.4, RED),
        ("上半年海外签约", 83.0, RED),
        ("12 月总排产", -17.6, NAVY),
        ("2027Q1 排产预期", -22.5, SLATE),
    ], x_right=0.790, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{:+.1f}%", label_size=8.4, value_size=9.4, scale=94.4)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "两个到期日", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("2027 年 1 月 1 日", "电池出口退税全面取消（此前已由 9% 降至 6%）。"),
        ("2027 年 9 月 1 日", "锂电消费税由 2% 提高到 4%。"),
        ("四季度", "海外客户提前锁价，国内企业加速报关。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.220, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_两个方向")


def fig2():
    fig, ax = page(
        "抢出口的四步",
        "从政策到排产，怎么传导",
        source="来源：政策公告；行业调研 2026-12。",
        punch="这不是需求爆发，是订单提前落地。",
        foot="说明：排产为行业调研口径，非实际产量。")

    flow(ax, [
        ("退税到期", "2027-01-01\n6 个点归零", RED),
        ("抢出口", "提前锁价\n加速报关", NAVY),
        ("四季度冲高", "出口 +94.4%\n按小时排发运", TEAL),
        ("一季度真空", "排产 -20%—-25%\n渠道消化库存", GRAY),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "1GWh 的账（按 4 亿元货值）", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("退税 6 个点", "约 2400 万元，折合 0.024 元/瓦时。"),
        ("消费税 2%", "约 800 万元，折合 0.008 元/瓦时。"),
        ("消费税 4%", "约 1600 万元，折合 0.016 元/瓦时。"),
        ("叠加", "出口每瓦时多出 2—4 分钱。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_抢出口链条")


def fig3():
    fig, ax = page(
        "三方各算各的账",
        "抢出口里谁得利、谁承压",
        source="来源：行业调研 2026-12；阿特斯三季报。",
        punch="出货数字好看，现金流不一定好看。",
        foot="说明：三方立场为公开信息与行业调研归纳。")

    columns(ax, [
        ("电芯厂", RED, "先出货",
         "· 12 月排产 -10%—-15%\n"
         "· 订单已排到 2027Q1\n"
         "· 抢报关赶窗口\n"
         "· 在途库存占用现金\n"
         "· 一季度要消化",
         "处境", "量在手上\n钱在账上\n现金在货上"),
        ("集成商", NAVY, "先锁价",
         "· 毛利率十几个点\n"
         "· 2—4 分钱不能吞\n"
         "· 提前锁定电芯\n"
         "· 报价要重算\n"
         "· 账期被拉长",
         "处境", "抢到货是本事\n谈好价是利润\n回款是命"),
        ("海外客户", TEAL, "先囤货",
         "· 欧洲脱销\n"
         "· 提前锁船期\n"
         "· 数据中心配储\n"
         "· 美国税率 48.4%\n"
         "· 靠海外产能绕开",
         "处境", "买的不是便宜\n是确定交付\n和确定价格"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三方账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
