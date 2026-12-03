# -*- coding: utf-8 -*-
"""
《机器人也开始被管出口了，管的是"腿式"》配套图表

事实口径（商务部、海关总署 2026 年第 63 号公告，科创板日报 2026-12-01）：
  · 对部分腿式机器人相关物项实施出口管制，2026-12-29 起实施。
  · 出口需依《出口管制法》《两用物项出口管制条例》向商务主管部门申请许可。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "第一次，机器人被纳入出口管制",
        "公告发布到实施，留了一个月",
        source="来源：商务部、海关总署 2026 年第 63 号公告，经科创板日报 2026-12-01 报道。",
        punch="这类东西的流向，需要被看见。",
        foot="事实来源：对部分腿式机器人相关物项实施出口管制，2026-12-29 起实施，需申请许可。")

    flow(ax, [
        ("2026.11 底", "公告发布\n列出管制物项", GRAY),
        ("2026.12.29", "正式实施\n出口须申请许可", NAVY),
        ("之后", "需说明最终用户\n与最终用途", TEAL),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "管辖依据与流程", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("依据", "《出口管制法》《两用物项出口管制条例》。"),
        ("对象", "部分腿式机器人相关物项——人形、四足等靠腿行走的平台。"),
        ("动作", "出口前向国务院商务主管部门申请许可。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_时间与范围")


def fig2():
    fig, ax = page(
        "为什么管的是「腿式」",
        "关键不在形状，在「能去哪里」",
        source="来源：基于公开信息的产业解释，不涉及任何具体军事应用。",
        punch="民用和军用的技术基础是同一套，很难切开。",
        foot="说明：本图为品类差异的解释，不代表任何产品的实际用途。")

    columns(ax, [
        ("轮式、固定式", SLATE, "用途高度限定",
         "· 依赖平整地面或固定工位\n"
         "· AGV、扫地机器人、产线机械臂\n"
         "· 场景边界清晰，易于界定\n"
         "· 两用属性弱",
         "特点", "管制必要性低，\n现有规则基本能覆盖。"),
        ("腿式", RED, "能走人能走的路",
         "· 上台阶、过碎石、进废墟\n"
         "· 能替代人进入危险区域\n"
         "· 技术底座与多种场景共通\n"
         "· 两用属性强",
         "特点", "难以按用途切开，\n只能按流向管。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图2_为什么是腿式")


def fig3():
    fig, ax = page(
        "对出口企业的四层影响",
        "流程、节奏、客户、合规",
        source="来源：基于公告条款的影响推演。",
        punch="对头部企业影响小，对中小出口商压力更大。",
        foot="说明：本图为影响面的定性分析，具体执行以主管部门要求为准。")

    rows = [
        ("流程变长", "一般贸易流程之外，增加许可申请环节。", SLATE),
        ("节奏受影响", "审批需要时间，海外客户会担心供应稳定性。", NAVY),
        ("客户结构变", "用途不清晰的订单可能拿不到许可，客户向可核查方集中。", TEAL),
        ("合规成本升", "需建立内部合规体系、做最终用户审查、留存记录。", RED),
    ]
    y = 0.700
    for name, note, color in rows:
        card(ax, 0.045, y - 0.096, 0.900, 0.106, color, lw=1.1)
        ax.text(0.070, y - 0.040, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.215, y - 0.040, note, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.105

    card(ax, 0.045, 0.180, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.217, "无人机走过的路，机器人正在走——被纳入管制，通常意味着品类从「生意」变成「战略」。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图3_对出口企业的影响")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
