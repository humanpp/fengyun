# -*- coding: utf-8 -*-
"""《EVA粒子涨了3%，光伏胶膜却跌了7.68%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "光伏胶膜：上游涨，下游跌",
        source="来源：Mysteel、生意社、SMM、同花顺（2026-12-28/29）。",
        punch="粒子涨 3%，胶膜月跌 7.68%。",
        foot="说明：粒子为部分牌号日涨幅；胶膜为透明 EVA 420g/㎡ 现货价。")

    kpi_row(ax, [
        ("EVA 粒子基准价", "10,650 元/吨", "部分牌号单日 +3%", RED),
        ("透明 EVA 胶膜", "5.29 元/㎡", "420g/㎡，月跌 7.68%", NAVY),
        ("白色 EVA 胶膜", "5.79 元/㎡", "420g/㎡", SLATE),
        ("12 月组件排产", "38.18GW", "产能利用率 45%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么粒子涨、胶膜跌：三件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("粒子紧", "宁波台塑停车、浙江石化 2# 线检修；发泡料缺货带动光伏料"),
        ("胶膜松", "胶膜产能过剩、同质化，组件厂压价，价格战未停"),
        ("组件弱", "12 月排产 38.18GW、产能利用率 45%；1—11 月装机 -48.34%"),
        ("成本高", "420g/㎡ 胶膜粒子成本约 4.33 元/㎡，占售价约八成"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "胶膜价格",
        "光伏 EVA 胶膜现货价（元/平方米，2026-12-28）",
        source="来源：同花顺 iFinD、SMM（2026-12-28）。",
        punch="白色 5.79、透明 5.29、抗 PID 5.07。",
        foot="说明：白色、透明为 420g/㎡；抗 PID 透明为 400g/㎡，克重不同。")

    vbars(ax, [
        ("白色 EVA\n420g", 5.79, NAVY),
        ("透明 EVA\n420g", 5.29, TEAL),
        ("抗 PID\n400g", 5.07, SLATE),
    ], x0=0.060, base_y=0.385, max_h=0.275, width=0.200, gap=0.140,
        scale=7.0, label_size=7.6, value_size=10.5, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "按 420g/㎡、粒子 10,300 元/吨估算，原料成本约 4.33 元/㎡",
            fontsize=7.8, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "胶膜售价 5.29 元/㎡，扣掉粒子成本只剩约 0.96 元覆盖其他成本与利润。",
            fontsize=7.0, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_胶膜价格")


def fig3():
    fig, ax = page(
        "三层账",
        "光伏胶膜这条链：粒子、胶膜、组件",
        source="来源：Mysteel、生意社、SMM（2026-12-28/29）。",
        punch="胶膜的价格，由组件排产决定。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("粒子", NAVY, "涨 3%",
         "EVA 粒子；\n宁波台塑\n停车、浙石化\n2# 线检修；\n发泡料结构性\n缺货；\n光伏级主流\n10,200—\n10,400 元/吨；\n基准价\n10,650 元。",
         "状态", "供应偏紧"),
        ("胶膜", RED, "月跌 7.68%",
         "透明 EVA\n420g：5.29\n元/㎡；\n白色 5.79\n元/㎡；\n抗 PID 400g：\n5.07 元/㎡；\n粒子成本约\n4.33 元/㎡；\n产能过剩。",
         "状态", "两头受挤"),
        ("组件", TEAL, "排产 38GW",
         "12 月排产\n38.18GW、\n产能利用率\n45%；\n1—11 月装机\n142GW、\n同比 -48.34%；\n182 TOPCon\n组件 0.695\n元/瓦。",
         "状态", "需求不接"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
