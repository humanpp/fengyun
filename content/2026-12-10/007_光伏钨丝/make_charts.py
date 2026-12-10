# -*- coding: utf-8 -*-
"""《一根比头发还细的钨丝，吃掉了全球 5% 到 8% 的钨》配套图表

事实口径：
  · 光伏钨丝份额 2025 年初 20% → 2026 年 2 月超 70%。
  · 仅此一项拉动全球钨消费 5%—8%；中国占全球消费七成以上。
  · 2026 年海外钨矿新增产能不足 5000 吨；12 月上半月黑钨精矿长单 40.5 万元/标吨。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, vbars, flow)


def fig1():
    fig, ax = page(
        "一根线与五个点",
        "光伏钨丝替代的四个数",
        source="来源：中国报道 2026-03-23；上海钢联与章源钨业报价 2026-12-07。",
        punch="小切口，大杠杆：用量占比不大，但新增、刚性、不可逆。",
        foot="说明：份额与拉动量为业内测算口径，不同机构差异较大。")

    kpi_row(ax, [
        ("钨丝在金刚线中份额", "70% 以上", "2025 年初为 20%", NAVY),
        ("拉动全球钨消费", "5%—8%", "仅替代这一项", RED),
        ("黑钨精矿长单", "40.5 万元", "每标吨，12 月上半月", SLATE),
        ("海外新增产能", "不足 5000 吨", "2026 年，新矿要两年", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么换一根线能改写一个品种", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("逻辑", "线越细切缝越窄，出片越多；钨强度高，能比钢丝做得更细。"),
        ("刚性", "切片厂不会退回钢丝，退回去意味着切片成本上升。"),
        ("杠杆", "钨的盘子小、供给没有弹性，5% 的新增就足以改写平衡。"),
        ("一句话", "价格不是被总量推着走的，是被边际增量推着走的。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_一根线与五个点")


def fig2():
    fig, ax = page(
        "四道加工",
        "从钨矿到一把刀",
        source="来源：上海钢联、产联社有色价格周报 2026-12。",
        punch="涨价的红利先在资源端兑现，渗不到加工端时，加工端自己扛。",
        foot="说明：报价为长单挂牌价，与现货散单成交价存在差异。")

    flow(ax, [
        ("钨精矿", "65 度黑钨\n38.8 万元/吨", RED),
        ("仲钨酸铵", "APT\n57 万元/吨", NAVY),
        ("钨粉与碳化钨", "按粉末牌号\n报价分批", SLATE),
        ("硬质合金刀具", "卖给机械\n加工厂", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "传导在哪一道停住", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("前两道｜走得通", "头部钨企依托长单挺价，精矿与 APT 重心同步上移。"),
        ("第三道｜跟不上", "下游合金与刀具企业谨慎采购，粉末端跟涨有限。"),
        ("第四道｜涨不动", "刀具涨价客户会找替代、延长换刀、压库存，难度最高。"),
        ("一句话", "越往终端走，传导越弱，这是资源品的通例。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.212, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_四道加工")


def fig3():
    fig, ax = page(
        "为什么是钨",
        "供给刚性的三个条件",
        source="来源：中国报道 2026-03-23；产联社 2026-12；证券日报网 2026-12-10。",
        punch="海外新增不足 5000 吨，新矿投产要两年，需求却按季度变。",
        foot="说明：产能与周期为行业通行口径，具体项目差异较大。")

    vbars(ax, [
        ("2025 年初", 20, SLATE),
        ("2026 年 2 月", 70, RED),
    ], x0=0.160, base_y=0.385, max_h=0.275, width=0.140, gap=0.120,
        scale=70.0, label_size=9.0, value_size=13.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "渗透率两年从两成到七成", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "但硅片在减产：2026 上半年国内硅片产量 293GW、同比降 7.3%。渗透率上升与总量下降同时发生，净效果要两个数一起看。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_为什么是钨")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
