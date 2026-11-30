# -*- coding: utf-8 -*-
"""
《一种金属的出口被停了，全球七成的产量在它手里》配套图表

事实口径（上海证券报、同花顺财经 2026-11-29）：
  · 刚果（金）11-23 宣布，自 11-30 起暂停全部钴出口，覆盖全部品类，
    已发配额不豁免，四个月后评估。
  · 刚果（金）2025 年钴产量约占全球 74.2%。
  · 11-27 国内钴价 34.9 万元/吨，一周涨逾 34%。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, hbars)


def fig1():
    fig, ax = page(
        "一个数字，说明风险在哪",
        "刚果（金）占全球钴产量的比例",
        source="来源：行业统计（2025 年产量口径）。为产量占比，非储量占比。",
        punch="定价权从来不只是供需问题，也是地缘问题。",
        foot="事实来源：刚果（金）2025 年钴产量约占全球 74.2%；"
             "11-30 起暂停全部品类出口。")

    hbars(ax, [
        ("刚果（金）", 74.2, RED),
        ("其他所有国家合计", 25.8, SLATE),
    ], x_right=0.800, y_top=0.668, step=0.115, bar_h=0.080,
        value_fmt="{:.1f}%", label_size=8.8, value_size=11.0, scale=74.2)

    card(ax, 0.045, 0.300, 0.900, 0.180, LIGHT, face="white")
    ax.text(0.068, 0.455, "禁令的三个「不」", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.435, 0.435], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("不分类", "工业、半工业、小规模、手工采矿所得，全部覆盖。"),
        ("不豁免", "已发放的配额、额度与出口许可，都不能作为豁免依据。"),
        ("不结转", "暂停前已分配但未发运的货源，不自动结转。"),
    ]
    y = 0.398
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.5, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图1_七成四")


def fig2():
    fig, ax = page(
        "三条替代路径，都指向同一个方向",
        "减少对单一来源的依赖",
        source="来源：基于公开信息的机制梳理。",
        punch="最彻底的解法，是从需求端消除依赖。",
        foot="说明：本图为替代路径的归纳，不含产能与成本的具体测算。")

    columns(ax, [
        ("技术替代", NAVY, "不用钴的电池",
         "· 磷酸铁锂不需要钴\n"
         "· 近年占动力电池比重显著提升\n"
         "· 代价：能量密度相对较低\n"
         "· 对主流车型可接受",
         "特点", "从需求端消除依赖，\n最彻底，但需时间。"),
        ("回收", TEAL, "城市矿山",
         "· 头部企业镍钴锰回收率可达 99.6%\n"
         "· 不依赖进口，相当于二次资源\n"
         "· 但回收量取决于退役电池量\n"
         "· 退役潮刚开始，短期难成规模",
         "特点", "长期重要，\n短期供给有限。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    card(ax, 0.045, 0.190, 0.900, 0.095, LIGHT, face=PALE)
    ax.text(0.068, 0.252, "第三条路：印尼的伴生钴。但它是镍的副产品，产量跟着镍走，不能独立调节，供给弹性有限。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.215, "一周涨 34% 说明市场在提前定价，但短期价格波动受情绪影响大。",
            fontsize=7.6, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图2_三条替代路径")


def fig3():
    fig, ax = page(
        "影响的三层，时间尺度不同",
        "短期是成本，中期是结构，长期看技术",
        source="来源：基于公开信息的产业推演。",
        punch="钴价长期高位，会加速「去钴化」。",
        foot="说明：本图为影响层次的定性分析，不构成价格预测。")

    flow(ax, [
        ("短期", "正极材料成本上升\n三元车型压力大", RED),
        ("中期", "更多车型转向铁锂\n需求结构变化", SLATE),
        ("长期", "回收与替代技术\n决定依赖程度", NAVY),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "对普通人的三个判断", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("不会立刻涨", "原材料涨价传到终端通常要几个月，企业会先消化一部分。"),
        ("看电池类型", "三元电池车型成本压力更大，铁锂车型相对稳定。"),
        ("手机影响小", "单机钴用量少，成本变化不明显。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图3_影响的三层")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
