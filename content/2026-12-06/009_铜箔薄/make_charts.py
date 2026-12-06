# -*- coding: utf-8 -*-
"""《一吨铜箔薄掉 3.5 微米，价格贵一万二》配套图表

事实口径（长江有色金属网 2026-12-03）：
  · 4.5μm 131000 元/吨、6μm 120500 元/吨、8μm 118750 元/吨。
  · 长江现货 1# 铜 100740 元/吨。
  · 6μm 加工费曾由约 5 万元/吨跌至 2 万元以下。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "同样一吨铜，差 3.5 微米",
        "锂电铜箔与铜价对比（元/吨）",
        source="来源：长江有色金属网 2026-12-03。",
        punch="10 万是铜，剩下的是加工费。",
        foot="说明：现货报价，未扣加工损耗与财务成本。")

    hbars(ax, [
        ("4.5 微米铜箔", 131000, RED),
        ("6 微米铜箔", 120500, NAVY),
        ("8 微米铜箔", 118750, SLATE),
        ("长江现货铜", 100740, GRAY),
    ], x_right=0.780, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{:,.0f}", label_size=8.4, value_size=9.0, scale=131000)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "价差就是加工费的梯度", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("4.5 与 8 微米", "价差 12250 元，全部落在加工费上。"),
        ("4.5 与 6 微米", "价差 10500 元，薄 1.5 微米的溢价。"),
        ("铜的部分", "10 万左右，涨跌跟着铜价走，不产生毛利。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.200, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_三个规格")


def fig2():
    fig, ax = page(
        "钱在哪个环节",
        "从铜到箔，加工费走了三步",
        source="来源：长江有色金属网 2026-12-03；行业研究 2026-12。",
        punch="铜是公开的，加工费是本事。",
        foot="说明：加工费为价格减铜价的简化测算。")

    flow(ax, [
        ("铜价 10 万", "随行就市\n不产生毛利", GRAY),
        ("加工费", "从 5 万跌到 2 万\n再逐季修复", RED),
        ("薄规格", "4.5 微米\n精度与良率", NAVY),
        ("溢价 1.2 万", "技术定价\n不是成本定价", TEAL),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "越薄，难在哪", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("厚度公差", "薄到 4.5 微米，波动零点几微米就局部过薄。"),
        ("针孔率", "一个针孔就是一处隐患，可能形成锂枝晶。"),
        ("断带", "抗拉强度低，卷绕张力下容易断，良率直掉。"),
        ("结果", "6 到 4.5 微米不是优化，是工艺重构。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.172, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_加工费在哪")


def fig3():
    fig, ax = page(
        "同一个行业，三种命运",
        "锂电铜箔、标准电子铜箔、HVLP",
        source="来源：上市公司三季报；行业研究 2026-12。",
        punch="HVLP 的缺口是 24% 到 40%，那不是价格问题。",
        foot="说明：缺口为机构测算值，口径存在差异。")

    columns(ax, [
        ("锂电铜箔", NAVY, "薄者生存",
         "· 4.5 微米 13.1 万\n"
         "· 8 微米 11.9 万\n"
         "· 产能利用率约 95%\n"
         "· 钠电长期替代\n"
         "· 2027 新增供给",
         "关键", "薄化省铜\n电池厂愿意\n为它付溢价"),
        ("标准电子箔", GRAY, "被两头挤",
         "· 产能过剩\n"
         "· 加工费上不去\n"
         "· 铜价一涨就吃亏\n"
         "· 客户压价\n"
         "· 只能等出清",
         "关键", "没有技术溢价\n只能拼成本\n最先被淘汰"),
        ("HVLP", RED, "稀缺定价",
         "· Rz 降到 0.5 微米\n"
         "· 三井、古河主导\n"
         "· 2026 缺口约 24%\n"
         "· 2027 缺口约 40%\n"
         "· AI 服务器拉动",
         "关键", "覆铜板厂买单\n价格不敏感\n进得去就长期"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三种铜箔")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
