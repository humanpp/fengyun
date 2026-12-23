# -*- coding: utf-8 -*-
"""《JKM 涨到 32 美元，国内气价只跟着涨了一半》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "供应冲击",
        "霍尔木兹一堵，亚洲最贵",
        source="来源：同花顺 2026-11-13；新浪财经 2026-11-27。",
        punch="不是少一点点，是一个巨头两成贸易量被卡住。",
        foot="说明：单位为美元/百万英热单位，JKM 为亚洲现货基准。")

    kpi_row(ax, [
        ("JKM 10 月末", "32.125 美元", "7 月还在 4—5 美元", RED),
        ("霍尔木兹", "不足三成", "LNG 船通行量", NAVY),
        ("卡塔尔份额", "全球约 20%", "LNG 贸易量", SLATE),
        ("中国 3 月进口", "−42.8%", "自卡塔尔 98.8 万吨", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么亚洲涨得最猛", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("依赖", "2025 年约 89% 的波斯湾出口 LNG 流向亚洲。"),
        ("停摆", "3 月海峡 LNG 船日均从 6 艘掉到 0 艘。"),
        ("错位", "3—6 月 JKM 对 TTF 平均溢价扩大到 2.1 美元。"),
        ("结果", "亚洲与欧洲抢同一批船货，两边同时偏紧。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_供应冲击")


def fig2():
    fig, ax = page(
        "为什么国内跟不动",
        "八成是长协，只有一成是现货",
        source="来源：三个皮匠报告 2026；行业公开数据。",
        punch="大部分海气比国产液便宜，这是常态。",
        foot="说明：占比为 2025 年中国 LNG 进口结构口径。")

    vbars(ax, [
        ("长协占比\n（%）", 80.0, NAVY),
        ("现货占比\n（%）", 13.0, RED),
        ("接收站利用率\n（%）", 39.0, TEAL),
    ], x0=0.080, base_y=0.385, max_h=0.275, width=0.100, gap=0.070,
        scale=100.0, label_size=8.0, value_size=11.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "长协挂钩油价与亨利港，成本滞后于现货", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "HH 挂钩约 3,000 元/吨；油价挂钩约 4,800—5,600 元/吨；JKM 折算约 11,523 元/吨。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_内外价差")


def fig3():
    fig, ax = page(
        "宽松推迟到 2028",
        "中东没恢复，新产能要等",
        source="来源：IEA、睿咨得能源 2026 预测；同花顺。",
        punch="长期有需求，短期没增量。",
        foot="说明：年份为机构判断，不代表具体价格预测。")

    columns(ax, [
        ("2026", RED, "紧平衡",
         "中东未恢复。\n\n冬季刚需叠加。\n\nJKM 在 17—29 美元\n高位震荡。\n\n国内出厂价\n6,000—8,000 元/吨。",
         "状态", "外紧内松。"),
        ("2027", NAVY, "仍紧",
         "机构判断\n仍维持\n紧平衡。\n\n新增供给\n被中东缺口\n抵消。\n\n长约仍是锚。",
         "状态", "缓冲为主，\n跟涨有限。"),
        ("2028", TEAL, "重回宽松",
         "北美、东非、\n卡塔尔北部\n新产能集中投产。\n\n新增约\n1.5 亿吨/年。\n\n才重回买方市场。",
         "含义", "价格周期\n的拐点。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_宽松推迟到2028")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
