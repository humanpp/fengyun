# -*- coding: utf-8 -*-
"""《一条轮胎亏 78 块，厂里涨价函只敢写 3%》配套图表

事实口径：
  · 顺丁 +55.07%、丁苯 +49.93%、炭黑 +46.86%、天胶 +27.34%（同比）。
  · 原材料占成本七成以上；制造成本较年初涨超 30%；涨价函主流 2%—5%。
  · 经济型全钢胎单条账面亏约 78 元。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, flow)


def fig1():
    fig, ax = page(
        "成本涨三成，价格涨 3%",
        "四种主要原料的同比涨幅（%）",
        source="来源：生意社，经海报新闻 2026-12-04 引述。",
        punch="涨价函写 3%，成本涨超 30%——中间那 27 个点自己扛。",
        foot="说明：为同比口径，成本传导存在时滞；涨价幅度为渠道函建议价。")

    hbars(ax, [
        ("顺丁橡胶", 55.07, RED),
        ("丁苯橡胶", 49.93, NAVY),
        ("炭黑", 46.86, TEAL),
        ("天然橡胶", 27.34, SLATE),
    ], x_right=0.800, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="+{:.1f}%", label_size=8.8, value_size=10.0, scale=55.07)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "三个数字放在一起", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("成本涨", "三角口径：整体制造成本较年初上涨超过 30%。"),
        ("价格涨", "十余家同日调价，主流幅度 2%—5%，矿用胎 7%—10%。"),
        ("还亏着", "经济型全钢胎单条账面亏损约 78 元。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_成本与涨价")


def fig2():
    fig, ax = page(
        "七成的钱买原料",
        "轮胎成本的三个压力源",
        source="来源：海报新闻 2026-12-04；欧委会贸易防护调查。",
        punch="原料占七成，这个行业天生就没什么缓冲。",
        foot="说明：成本占比为行业通行口径，不同规格与工厂差异较大。")

    columns(ax, [
        ("压力一", RED, "原料七成",
         "· 天胶 25%—30%\n"
         "· 丁苯 15%—20%\n"
         "· 顺丁约 5%\n"
         "· 炭黑 15%\n"
         "· 合计超六成，全项超七成",
         "结果", "原料一涨\n利润立刻\n被吃掉"),
        ("压力二", NAVY, "贸易税率",
         "· 欧盟反补贴合并最高 52%\n"
         "· 玲珑合计 30.88%\n"
         "· 永盛 48.02%\n"
         "· 出口成本直接抬升\n"
         "· 只能靠海外基地绕开",
         "结果", "产能出海\n不是选择\n是必须"),
        ("压力三", TEAL, "渠道层级",
         "· 厂到省代到市代\n"
         "· 再到修理厂到车主\n"
         "· 每层都要利润\n"
         "· 需求弱不敢全传\n"
         "· 涨幅被中间吃掉",
         "结果", "函上生效\n终端没动\n库存前移"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_三种成本")


def fig3():
    fig, ax = page(
        "为什么涨不动",
        "三个决定传导能力的条件",
        source="来源：行业公开资料汇总，2026-12。",
        punch="客户分散是好事，产品同质和需求偏弱是坏事——两坏一好。",
        foot="说明：为一般性分析框架，不针对特定企业。")

    flow(ax, [
        ("下游集中度", "客户越分散\n越容易传", TEAL),
        ("产品差异化", "越难替代\n越容易传", RED),
        ("需求强弱", "需求越旺\n越容易传", NAVY),
        ("轮胎的答案", "一好两差\n只能传一点", SLATE),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "限定词比幅度更重要", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("一张函的范围", "国内、零售、全钢子午胎——三个词把范围切得很窄。"),
        ("为什么这么切", "零售能谈价，配套要重谈，海外看竞争格局。"),
        ("函窄口径宽", "海外和半钢不是没调，只是没写在那张纸上。"),
        ("看什么", "涨的是哪个细分、限定词是什么，比涨几个点更有信息。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_涨价为什么传不下去")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
