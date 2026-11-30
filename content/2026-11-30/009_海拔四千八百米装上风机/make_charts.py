# -*- coding: utf-8 -*-
"""
《海拔 4800 米，装上了 10 台风机》配套图表

事实口径（新华网 2026-11-30，记者刘洪明）：
  · 2026-11-29 中广核阿里改则县 5 万千瓦风电项目全容量并网。
  · 海拔 4600—4800 米；10 台 5MW 机组；叶轮直径 193 米、扫风面积近 3 万平方米。
  · 配套 110kV 升压站 + 10MW/40MWh 构网型储能；预计年上网电量 1.3 亿千瓦时。
  · 年减标煤约 4.1 万吨、减碳约 10.6 万吨。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "几个参数，说明工程难度",
        "阿里改则县 5 万千瓦风电项目",
        source="来源：新华网 2026-11-30 报道。年上网电量为预计值。",
        punch="193 米的叶轮，扫风面积接近 4 个标准足球场。",
        foot="事实来源：海拔 4600—4800 米；10 台 5MW 机组；叶轮直径 193 米；"
             "年上网电量预计 1.3 亿千瓦时。")

    kpi_row(ax, [
        ("海拔", "4600–4800", "米", RED),
        ("单机容量", "5 MW", "共 10 台", NAVY),
        ("叶轮直径", "193 米", "扫风近 3 万㎡", TEAL),
    ], x0=0.045, y=0.575, w_each=0.283, h=0.145, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.185, LIGHT, face="white")
    ax.text(0.068, 0.458, "为什么空气稀薄反而要用更大的叶轮", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.438, 0.438], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.398, "空气密度低，单位面积捕获的风能就少。要靠更大的扫风面积把损失补回来。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.358, "配套 10MW/40MWh 构网型储能——在弱电网里，这不是锦上添花，是必需品。",
            fontsize=7.8, color=RED, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.322, "年减标煤约 4.1 万吨、减碳约 10.6 万吨。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图1_项目参数")


def fig2():
    fig, ax = page(
        "高原上建风机，难在三个地方",
        "都不是「把设备搬上去」能解决的",
        source="来源：新华网 2026-11-30 报道。技术解释为科普性说明。",
        punch="叶片、发电机、散热系统，都要为高原重新做。",
        foot="说明：本图为技术难点的科普解释，具体方案以建设方披露为准。")

    rows = [
        ("低气压绝缘", "空气稀薄，绝缘强度下降，电气设备更容易放电。", RED),
        ("电气散热", "空气稀薄散热差，同样功率下设备温度更高。", SLATE),
        ("高原气动载荷", "空气密度不同，叶片受力特性改变，需重新校核。", NAVY),
    ]
    y = 0.650
    for name, note, color in rows:
        card(ax, 0.045, y - 0.100, 0.900, 0.115, color, lw=1.2)
        ax.text(0.070, y - 0.042, name, fontsize=8.6, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.290, y - 0.042, note, fontsize=7.6, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.130

    card(ax, 0.045, 0.185, 0.900, 0.085, LIGHT, face=PALE)
    ax.text(0.068, 0.246, "阿里是典型弱电网：线路长、负荷小、抗扰动能力差。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.210, "构网型储能能主动建立电压与频率，风电的波动才不会直接冲击局部电网。",
            fontsize=7.8, color=DARK, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图2_三个技术难题")


def fig3():
    fig, ax = page(
        "对当地人的三层意义",
        "从「有电」到「电稳」",
        source="来源：新华网 2026-11-30 报道及基于公开信息的分析。",
        punch="证明了一件事：最不适合建电站的地方，也能把电稳定送出来。",
        foot="说明：本图为影响的定性分析，终端电价由政策决定，不由本项目直接决定。")

    flow(ax, [
        ("补上冬春缺口", "光伏冬季出力降\n风电补位", TEAL),
        ("多能互补", "与光伏、小水电\n形成组合", NAVY),
        ("弱电网支撑", "构网型储能\n稳住电压频率", SLATE),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "真正要观察的三件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("可靠性", "低温、强紫外、风沙叠加，运行一两年的故障率才是真答案。"),
        ("防除冰", "叶片结冰严重影响出力，也带来安全隐患。"),
        ("运维成本", "4800 米海拔，人员上去一趟都不容易，备件运输更贵。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_对当地的意义")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
