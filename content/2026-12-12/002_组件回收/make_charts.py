# -*- coding: utf-8 -*-
"""《同样一吨报废光伏板，正规厂倒贴 700，小作坊还给钱》配套图表

事实口径：
  · 累计退役量 2025 年 10GW、2030 年 30GW、2035 年 148GW，2040 年累计 253GW 约 2000 万吨。
  · 合规处置成本 500—700 元/吨，无资质主体约 300 元/吨。
  · 2026 年三份文件：3 月指导意见、8 月生态环境法典、6 月循环经济十五五规划。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, vbars, columns)


def fig1():
    fig, ax = page(
        "退役量的台阶",
        "全国光伏组件累计退役量（吉瓦）",
        source="来源：中国光伏行业协会退役量预测，转引自亚太新能源 2026-11-29。",
        punch="退役不是等来的，是算账算出来的。",
        foot="说明：为累计值预测，不同机构口径差异较大。")

    kpi_row(ax, [
        ("2025 年", "10 GW", "已经退下来的", SLATE),
        ("2030 年", "30 GW", "五年后翻三倍", NAVY),
        ("2035 年", "148 GW", "十五倍", RED),
    ], x0=0.050, y=0.600, w_each=0.285, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "再往后的账，量级变了", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("2040 年", "累计废弃约 253GW，折重约 2,000 万吨。"),
        ("2030 年后", "废弃量进入高峰期，约 140 万吨/年。"),
        ("一块板里", "玻璃加铝占九成以上；回收一吨约含 35 公斤银、700 公斤铝。"),
        ("值多少钱", "2030 年可回收原料价值约 77 亿元，2040 年累计约 1,100 亿元。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_退役量的台阶")


def fig2():
    fig, ax = page(
        "一吨的两个价",
        "同一吨退役组件，处置成本差 200 元",
        source="来源：上海市杨浦区人民政府转载 2026-10-19；江西商报 2026-10-23。",
        punch="差的不在技术，在运输、环保、合规这三项。",
        foot="说明：合规企业为 500—700 元/吨区间，图中取 700；小作坊约 300 元/吨。")

    vbars(ax, [
        ("小作坊", 300, GRAY),
        ("合规企业", 700, RED),
    ], x0=0.150, base_y=0.385, max_h=0.275, width=0.150, gap=0.120,
        scale=700.0, label_size=8.6, value_size=13.0, unit=" 元/吨")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "而报价的方向是反的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "合规企业要向电站收处置费（倒贴）；小作坊反而给电站返几百块。电站当然卖给小作坊，正规厂就收不到料。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_一吨的两个价")


def fig3():
    fig, ax = page(
        "三份文件，把账算到明处",
        "2026 年，付费这件事的性质变了",
        source="来源：上海市杨浦区人民政府转载 2026-10-19；亚太新能源 2026-11-29。",
        punch="最关键的一环是第三份：付费主体从「退役时再说」变成「建站时预留」。",
        foot="说明：此处只陈述文件内容与生效时间，不做政策推演。")

    columns(ax, [
        ("2026 年 3 月", NAVY, "指导意见",
         "工信部等六部门印发。\n\n首次给出量化目标：\n到 2027 年累计回收\n25 万吨；到 2030 年\n形成应对退役潮的\n综合利用能力。",
         "解决的是", "有目标，但没有\n指定谁掏钱。"),
        ("2026 年 8 月", RED, "生态环境法典",
         "8 月 15 日实施。\n\n把光伏回收纳入\n生产者责任延伸，\n原文是「应当」自行\n或委托有资质企业\n循环利用或处置。",
         "分量在于", "法律里的「应当」\n等于必须，\n且按日计罚。"),
        ("2026 年 6 月", TEAL, "十五五规划",
         "《循环经济发展\n十五五规划》。\n\n明确发电企业把\n退役设备回收处置费\n纳入电站建设\n运维成本。",
         "最关键的一环", "付费主体定了：\n建站时就预留，\n不必退役再谈。"),
    ], y=0.215, h=0.500, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三份文件")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
