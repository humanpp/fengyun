# -*- coding: utf-8 -*-
"""
《机器人看五次演示，就能学会一件事》配套图表

事实口径（英伟达 GTC 2026-12-01，经 IT之家、DoNews 2026-12-02 报道）：
  · GR00T 2：观看五次演示，任务成功率提升至 95%。
  · 组装三种玩具：引入推理智能体后成功率至少 97%（此前 71%—84%）。
  · Alpamayo 2 Edge：20 亿参数，从乘用车扩展至工业车辆、人形、移动、四足。
  · IGX Thor 通过 TÜV Rheinland 安全认证。
  · 美国制造业 380 万职位空缺、建筑业 30 万缺口。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "从「编程」到「示范」",
        "教机器人的方式变了",
        source="来源：英伟达 GTC 2026-12-01，经 IT之家、DoNews 报道。为特定测试任务结果。",
        punch="不是机器人变聪明了，是教它的方式变简单了。",
        foot="事实来源：观看五次演示，成功率提升至 95%；组装玩具成功率 97%（此前 71%—84%）。")

    kpi_row(ax, [
        ("学习样本", "5 次", "观看人类演示", NAVY),
        ("任务成功率", "95%", "学习后", TEAL),
        ("对比", "71→97%", "引入推理智能体前后", RED),
    ], x0=0.045, y=0.575, w_each=0.283, h=0.145, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.190, LIGHT, face="white")
    ax.text(0.068, 0.462, "两种教法，差别在哪", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.442, 0.442], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("过去", "工程师写程序：A 点抓取、沿轨迹移动、按角度放下。"),
        ("现在", "工人做一遍，机器人模仿。换产品再做一遍即可。"),
        ("好处", "不用停线几天重新调试，柔性制造才真正可行。"),
    ]
    y = 0.405
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.3, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图1_五次演示")


def fig2():
    fig, ax = page(
        "为什么现在能做到",
        "三个条件同时成熟",
        source="来源：基于公开报道的技术分析。",
        punch="仿真里练几百万次，不用碰真机。",
        foot="说明：本图为技术条件的归纳，不含训练成本数据。")

    flow(ax, [
        ("模型懂动作", "不只识别物体\n还理解动作与状态", NAVY),
        ("仿真造数据", "虚拟环境练百万次\n大幅降低训练成本", TEAL),
        ("推理提成功", "不只模仿\n还判断做得对不对", RED),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "机器人的定位变了", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.412, "美国制造业 380 万职位空缺、建筑业 30 万缺口——中国同样面临「招不到上产线的年轻人」。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "机器人的价值，从「替代人力」变成「填补没人愿意端的碗」。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "但能被「演示几次就学会」的工序，通常也是重复性较高的工序。",
            fontsize=7.8, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图2_为什么现在能做到")


def fig3():
    fig, ax = page(
        "对工厂与岗位的影响",
        "从「操作机器」到「教机器」",
        source="来源：基于公开信息的产业推演。",
        punch="手快不再是优势，会判断、会处理异常才是。",
        foot="说明：本图为影响的定性分析，不构成就业预测。")

    columns(ax, [
        ("岗位内容", NAVY, "重新定义",
         "· 从操作机器，变成教机器\n"
         "· 从重复动作，变成处理异常\n"
         "· 需要懂流程、会判断\n"
         "· 技能的价值重新排序",
         "方向", "人机协作，\n不是简单替代。"),
        ("应用范围", TEAL, "从工厂扩出去",
         "· 导航模型从乘用车扩展\n"
         "· 覆盖工业车辆、移动机器人、四足\n"
         "· 场景包括农业、采矿、建筑、物流\n"
         "· 服务业也会受影响",
         "方向", "不只制造业，\n凡是「走动+搬运」的场景。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图3_对制造业的影响")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
