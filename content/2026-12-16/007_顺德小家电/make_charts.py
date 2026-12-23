# -*- coding: utf-8 -*-
"""《出口占八成，顺德小家电上半年利润掉了七成》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "收入降 5%，利润降 75%",
        "一家三十年 ODM 龙头的半年报",
        source="来源：公司 2026 年半年报；媒体公开报道。",
        punch="现金流在变好，利润在变差——那是防守，不是经营。",
        foot="说明：数据为公开半年报口径，未做任何调整。")

    kpi_row(ax, [
        ("营业收入", "74.2 亿元", "同比 −4.9%", NAVY),
        ("归母净利润", "1.36 亿元", "同比 −74.9%", RED),
        ("扣非净利", "1.19 亿元", "同比 −77.7%", SLATE),
        ("经营现金流", "1.35 亿元", "同比 +94.8%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "公司自己说的三个原因", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("需求", "市场偏弱，行业竞争加剧，价格竞争激烈。"),
        ("成本", "大宗原材料价格上涨，毛利率下降。"),
        ("汇率", "人民币升值，汇兑损失大幅增加。"),
        ("结构", "出口占八成、以美元结算。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_半年报的数")


def fig2():
    fig, ax = page(
        "三刀",
        "需求、成本、汇率",
        source="来源：公司半年报；行业统计 2026。",
        punch="10 块钱收入赚 6 毛，一点风吹草动就没了。",
        foot="说明：零售量为厨房小家电全渠道口径，财务费用为公司口径。")

    vbars(ax, [
        ("厨房小家电\n零售量", -14.6, RED),
        ("厨房小家电\n零售额", -4.8, NAVY),
        ("财务费用\n同比", 765.0, TEAL),
    ], x0=0.080, base_y=0.385, max_h=0.275, width=0.100, gap=0.070,
        scale=800.0, label_size=8.0, value_size=11.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "第三行量级不同：财务费用同比 +765.01%", fontsize=8.4, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "量降得比额多，说明均价在涨，但那是低价品退出的结果，不是高端化。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_三刀")


def fig3():
    fig, ax = page(
        "两条路",
        "代工靠分散抵周期，自研靠技术拿溢价",
        source="来源：公司公开信息；行业报道 2026。",
        punch="代的险写在报表上，自研的险写在组织里。",
        foot="说明：两类企业为公开案例对照，非同一口径。")

    columns(ax, [
        ("代工", NAVY, "净利率约 6%",
         "客户是品牌方。\n\n定价权在品牌。\n\n风险：汇率、关税、\n客户集中。\n\n产能可去印尼、\n越南。",
         "特征", "确定但薄。"),
        ("转型", RED, "买品牌 + 建海外",
         "1.98 亿美元\n买下摩飞商标专利。\n\n印尼建厂\n绕开关税。\n\n用代工现金流\n换资产。",
         "难点", "代工还在\n下滑。"),
        ("自研", TEAL, "海外增长数倍",
         "自研高速马达，\n国内多年销量第一。\n\n2026 年 1—5 月\n北美增近 4 倍、\n欧洲增近 200%。",
         "代价", "技术路线与\n组织能力的风险。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_两条路")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
