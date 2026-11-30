# -*- coding: utf-8 -*-
"""
《储能站开始「合租」了，一个站服务多个电站》配套图表

事实口径（新华社 2026-11-29；TaiyangNews 引述江苏清单）：
  · 江苏丰储共享储能 2026-11-29 南通如东并网，200MW/400MWh，投资约 7.95 亿元，126 亩。
  · 共享储能由「1 对 1」转为「1 对 N」，新能源企业可租赁满足配储需求。
  · 江苏清单 24 个项目、2.725GW、约 9.7GWh；2026 年底前开工、2027 年 10 月底前并网。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "从「每家备一台」，到「小区共用一台」",
        "共享储能改变的是资源配置方式",
        source="来源：新华社 2026-11-29 报道。项目收益结构与租赁价格未公开。",
        punch="建了但不用，是最贵的浪费。",
        foot="事实来源：丰储共享储能 200MW/400MWh、投资约 7.95 亿元、126 亩；"
             "共享储能由 1 对 1 转为 1 对 N。")

    columns(ax, [
        ("过去：1 对 1", GRAY, "每个电站自建",
         "· 电站旁边单独建一套储能\n"
         "· 规模小，单位造价高\n"
         "· 调用频率不高，多数时间闲置\n"
         "· 安全与运维各自负责",
         "问题", "钱花了，效果一般。\n责任散、能力参差。"),
        ("现在：1 对 N", NAVY, "一个站服务多个电站",
         "· 新能源企业租赁容量\n"
         "· 不必一次性投入几千万\n"
         "· 储能站规模上去，单位成本下降\n"
         "· 建在电网需要的地方",
         "变化", "初始投资下来，\n项目更容易算账。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图1_一对一到一对多")


def fig2():
    fig, ax = page(
        "江苏一口气推了 24 个",
        "电网侧独立新型储能项目清单",
        source="来源：江苏省发改委清单，经 TaiyangNews 引述。清单口径，进度可能调整。",
        punch="储能建在负荷中心，比建在电源侧更解决问题。",
        foot="事实来源：24 个项目、2.725GW、约 9.7GWh；2026 年底前开工、"
             "2027 年 10 月底前并网；最大单体 250MW/1GWh。")

    kpi_row(ax, [
        ("项目数量", "24 个", "电网侧独立储能", NAVY),
        ("合计规模", "2.725GW", "约 9.7GWh", TEAL),
        ("上线节点", "2027.10", "底前并网投运", RED),
    ], x0=0.045, y=0.570, w_each=0.283, h=0.145, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.190, LIGHT, face="white")
    ax.text(0.068, 0.462, "为什么是江苏", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.442, 0.442], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("负荷大省", "用电需求大，调节压力大，储能建在这里更解决问题。"),
        ("新能源增长快", "装机上来之后，消纳压力直接体现在电网侧。"),
        ("单体规模", "以 100MW/400MWh 为主，最大单体 250MW/1GWh。"),
    ]
    y = 0.405
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图2_江苏的项目清单")


def fig3():
    fig, ax = page(
        "共享的三个现实难题",
        "关键不在技术，在合约设计",
        source="来源：基于公开信息的机制推演。",
        punch="「共享」两个字听起来简单，做起来全是细节。",
        foot="说明：本图为本模式的机制分析，不针对任何具体项目。")

    flow(ax, [
        ("租户从哪来", "周边电站够不够\n愿不愿租", GRAY),
        ("租金怎么定", "高了自建\n低了回不了本", SLATE),
        ("优先级怎么排", "一个站多个客户\n调度先满足谁", RED),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "对普通人的三层影响", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("身边会有", "200MW/400MWh 站占地 126 亩，噪音与消防要求是现实问题。"),
        ("电费结构", "储能投资要有回报，成本最终进入电力系统账本。"),
        ("停电风险", "负荷中心的储能在极端天气下能顶上，这是「韧性」。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_三方算账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
