# -*- coding: utf-8 -*-
"""《光刻胶断供半年，进口掉了 95%，国产只顶上了 3%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "五档胶，五道台阶",
        "波长越短，能画的线越细，胶越难做",
        source="来源：国投证券研报、三个皮匠报告 2026；海关总署进口数据。",
        punch="越高端的胶越难做，国产比例就越低。",
        foot="说明：国产化率为公开研报口径，不同分母下读数有差异。")

    kpi_row(ax, [
        ("进口跌幅", "-95%", "2,200 吨 → 111.3 吨", RED),
        ("KrF 国产率", "约 3%", "个位数，头部在放量", NAVY),
        ("ArF 国产率", "不足 1%", "刚过验证、刚起量", SLATE),
        ("EUV 国产率", "零", "停在前期预研", GRAY),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "五档胶和它们的国产位置", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("g 线 / i 线", "365—436 纳米｜国产 20%—25%，已经站住"),
        ("KrF", "248 纳米｜国产个位数，树脂已打通，正在放量"),
        ("ArF", "193 纳米｜国产不足 1%，卡在树脂、PAG、纯试剂"),
        ("EUV", "13.5 纳米｜国产为零，主流选择是先攻 KrF 和 ArF"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.205, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_五档胶的距离")


def fig2():
    fig, ax = page(
        "成本的古怪结构",
        "树脂只占胶的一小部分，却占成本的大头",
        source="来源：国投证券《光刻胶》研报；三个皮匠报告 2026。",
        punch="光刻胶企业不是配方公司，是材料公司。",
        foot="说明：KrF 为原材料成本构成；ArF 为树脂占原材料成本比重。")

    hbars(ax, [
        ("KrF 树脂（占原料成本）", 75, RED),
        ("ArF 树脂（占原料成本）", 97, NAVY),
        ("ArF 树脂（占质量比）", 10, GRAY),
    ], x_right=0.740, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}%", label_size=8.4, value_size=9.4, scale=100.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.418, "同一个功能，价差 20 倍", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "感光剂 PAG：g/i 线 600—700 元/公斤｜KrF 0.5—1.5 万元｜ArF 1.5—30 万元",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "ArF 单体 3,000—10,000 元/公斤，是 KrF 单体的 3—10 倍。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_成本的结构")


def fig3():
    fig, ax = page(
        "两个时间对不上",
        "胶只能放半年，验证要一年半",
        source="来源：行业调研口径 2026；国投证券研报。",
        punch="你必须在上一批胶用完之前，验证还没做出来的下一批。",
        foot="说明：验证周期按供应安全压力下的压缩口径，各厂差异较大。")

    columns(ax, [
        ("保质期", NAVY, "3—6 个月",
         "光刻胶放不住。\n\n晶圆厂无法\n大量囤货。\n\n头部存储厂曾披露\n库存只够 60 天。",
         "含义", "库存不是缓冲，\n是倒计时。"),
        ("验证期", RED, "12—18 个月",
         "送样、单片验证、\n小批流片、\n批量流片、\n良率跟踪、切换。\n\n过去要 3—5 年。",
         "矛盾", "胶放不到\n验证结束。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.440)

    save(fig, "图3_两个时间对不上")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
