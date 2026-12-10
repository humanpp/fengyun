# -*- coding: utf-8 -*-
"""《80 个零件压成 1 个，省下的钱又从售后走了》配套图表

事实口径：
  · 一体压铸良品率 65%—80%，传统冲压焊接 98% 以上。
  · 压铸机：800 吨约 120 万元，6000 吨约 5000 万元，12000 吨约 9000 万元。
  · 单件折旧接近 190 元；良率 70% 时单件实际投入约 1140 元，90% 时约 890 元。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "三笔账的开头",
        "一台大型压铸机的四个数",
        source="来源：行业研究整理 2026-12；力劲官网数据经中信建投整理；后市场公开报道。",
        punch="省的是一道工序，还的是三笔账。",
        foot="说明：良率为行业公开分享的区间值，不同企业与零件差异很大。")

    kpi_row(ax, [
        ("一体压铸良品率", "65%—80%", "传统冲压焊接 98%", RED),
        ("单件折旧", "近 190 元", "设备 1.5 亿、年产 10 万套", NAVY),
        ("良率 70% 时单件投入", "约 1140 元", "良率 90% 时约 890 元", SLATE),
        ("后底板整体更换", "2—4 万元", "公开报道常见区间", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么账要算三笔", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("省的是", "零件数、焊点、工序、产线长度，这些是变动成本。"),
        ("换成了", "折旧、试模、报废、售后赔付，这些是固定成本。"),
        ("差别在于", "产量下滑时，变动成本能扛，固定成本立刻亏。"),
        ("一句话", "它是一台产量放大器：产量够摊薄成本，不够放大亏损。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_三笔账的开头")


def fig2():
    fig, ax = page(
        "压铸机的价",
        "按锁模力分档的参考价格（万元）",
        source="来源：力劲官网数据，经中信建投整理。",
        punch="吨位每上一台阶，价格跳着涨，不是线性涨。",
        foot="说明：为设备参考价，不含模具与周边配套，实际项目差异较大。")

    hbars(ax, [
        ("6000 吨", 5000, NAVY),
        ("8000 吨", 7000, TEAL),
        ("12000 吨", 9000, RED),
    ], x_right=0.800, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{} 万", label_size=8.6, value_size=9.4, scale=9000.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "为什么超大型机不是小机器的放大版", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("结构要重构", "合模机构、压射系统、模板尺寸都要重新设计，成本非线性增长。"),
        ("门槛在供给", "全球能生产 6000 吨以上压铸机的企业数量有限。"),
        ("账在产量", "设备单价高不可怕，可怕的是产量摊不开折旧。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.226, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_压铸机的价")


def fig3():
    fig, ax = page(
        "三笔账",
        "省下来的钱，在三个地方还回去",
        source="来源：行业研究整理 2026-12；汽车后市场与保险行业公开报道。",
        punch="制造成本、折旧、良率、售后、保费，五项要一起算。",
        foot="说明：各项为行业区间值，不同企业与车型差异较大。")

    columns(ax, [
        ("第一笔", RED, "折旧",
         "设备加模具配套 1.5 亿元\n按 8 年折旧\n年产 10 万套\n单件折旧近 190 元\n产量砍半就翻倍",
         "产量一掉就吃利润", "回本窗口\n只有中间两年"),
        ("第二笔", NAVY, "良率",
         "爬坡期良率 60%—70%\n成熟线 90% 上下\n良率 70% 单件投入 1140 元\n良率 90% 降到 890 元\n10 万件差 2500 万",
         "双重损失", "多投料\n少回款"),
        ("第三笔", TEAL, "售后",
         "几十个零件合成一件\n局部损伤没法局部修\n后底板更换 2—4 万元\n赔付上去保费跟着涨\n残值再打折",
         "省的钱吐回去", "时间推后\n所以被忽略"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三笔账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
