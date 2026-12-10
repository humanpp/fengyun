# -*- coding: utf-8 -*-
"""《六氟跌了 6.57%，电解液龙头净利涨 827%》配套图表

事实口径：
  · 12 月 7 日六氟磷酸锂 72500 元/吨（-500），产能利用率 83.6%。
  · 天赐材料前三季营收 235.42 亿（+117.12%）、净利 39.02 亿（+827.68%）。
  · 磷酸铁锂电解液 28100 元/吨（-300）。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "一个在跌，一个在涨",
        "六氟磷酸锂与电解液龙头：价格与业绩",
        source="来源：我的钢铁网 2026-12-07；公司三季报。",
        punch="价格跌 6.57%，龙头净利涨 827%。",
        foot="说明：净利为同比口径，去年同期基数较低。")

    kpi_row(ax, [
        ("六氟价格", "72,500", "元/吨，日跌 500", RED),
        ("月初跌幅", "-6.57%", "基准价 72,875", RED),
        ("产能利用", "83.6%", "环比 -6 个百分点", SLATE),
        ("龙头净利", "+827%", "39.02 亿元", NAVY),
    ], x0=0.050, y=0.560, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.235, 0.900, 0.240, LIGHT, face="white")
    ax.text(0.068, 0.442, "同一家公司，两组数字", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.424, 0.424], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("营收", "235.42 亿元，同比增长 117.12%。"),
        ("净利", "39.02 亿元，同比增长 827.68%。"),
        ("开工", "电解液与六氟产能利用率基本满产。"),
        ("结构", "动力占 82%，储能占 14%。"),
        ("规划", "2027 年底电解液产能约 180 万吨。"),
    ]
    y = 0.390
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.036

    save(fig, "图1_四个数字")


def fig2():
    fig, ax = page(
        "钱是怎么流过去的",
        "同一个跌价，两种报表",
        source="来源：公司公告；行业研究 2026-12。",
        punch="跌价对买料的人是损失，对造料的人是红利。",
        foot="说明：为简化示意，实际成本结构更复杂。")

    flow(ax, [
        ("六氟扩产", "武穴 1.2 万吨\n璞欣 1.2 万吨", RED),
        ("价格下行", "月初跌 6.57%\n利用率 83.6%", SLATE),
        ("外购厂受损", "库存减值\n售价跟跌", GRAY),
        ("一体化受益", "成本下降\n满产满销", NAVY),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "电解液为什么不跟着崩", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("不是兑水", "六氟 + 溶剂 + 添加剂，配方是核心。"),
        ("认证慢", "换供应商要重跑循环与安全，按季度算。"),
        ("产能也满", "六氟过剩不等于电解液过剩。"),
        ("结果", "原料跌 6.57%，电解液只跌约 1%。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_钱怎么流")


def fig3():
    fig, ax = page(
        "同一个跌价，三种处境",
        "产业链位置决定报表",
        source="来源：公司公告；我的钢铁网 2026-12-07。",
        punch="最稳的位置，是能自己供应自己的那一层。",
        foot="说明：三类企业为公开信息归纳。")

    columns(ax, [
        ("六氟厂", GRAY, "价格承压",
         "· 产能集中释放\n"
         "· 价格日跌 500\n"
         "· 利用率 83.6%\n"
         "· 库存跌价风险\n"
         "· 只能拼成本",
         "处境", "量在增\n价在跌\n利润被压"),
        ("一体化厂", NAVY, "两头受益",
         "· 六氟自供\n"
         "· 跌价即降本\n"
         "· 电解液满产\n"
         "· 配方有壁垒\n"
         "· 客户认证在手",
         "处境", "原料跌\n成品少跌\n中间是利润"),
        ("纯配液厂", RED, "两头受挤",
         "· 六氟靠外购\n"
         "· 库存先减值\n"
         "· 售价跟跌\n"
         "· 议价能力弱\n"
         "· 只能接散单",
         "处境", "买在高位\n卖在低位\n毛利被压扁"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三类玩家")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
