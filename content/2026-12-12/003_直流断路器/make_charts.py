# -*- coding: utf-8 -*-
"""《交流电一秒过零 100 次，直流一次也没有》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns)


def fig1():
    fig, ax = page(
        "四个关键数",
        "为什么直流断路器是另一套东西",
        source="来源：三个皮匠报告《直流断路器的发展现状》2026；中国日报网 2026。",
        punch="交流靠等一个时机，直流要自己造一个时机。",
        foot="说明：100 次/秒按 50 赫兹、每周期两次过零点计算。")

    kpi_row(ax, [
        ("交流电", "100 次/秒", "每周期 2 次过零点", NAVY),
        ("直流电", "0 次", "电流单向，无从等起", RED),
        ("机械式分断", "10—100 ms", "只能用于低压小功率", SLATE),
        ("固态分断", "微秒级", "快两个数量级", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "直流难在两件物理事实", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("没有过零点", "电弧建立后一直烧，要靠换流回路硬造一个过零瞬间。"),
        ("阻抗只有电阻", "短路电流几乎瞬间冲到峰值，动作窗口被压得极窄。"),
        ("所以不是改良", "是换流支路、吸收支路、控制时序的另一套体系。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.200, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.046

    save(fig, "图1_四个关键数")


def fig2():
    fig, ax = page(
        "三条路线，各管一段",
        "机械 / 混合 / 固态，分层共存不是替代",
        source="来源：三个皮匠报告《直流断路器的发展现状》2026。",
        punch="高压往混合式走，算力中心只有固态式能胜任。",
        foot="说明：渗透率指该路线在高压直流领域的应用占比。")

    columns(ax, [
        ("机械式", GRAY, "10—100 ms",
         "靠振荡回路\n人工制造过零点。\n\n成本最低、\n寿命最短。",
         "用在哪", "低压、小功率、\n可靠性要求不高。"),
        ("混合式", NAVY, "工程折中",
         "机械开关与\n半导体支路并联：\n通流走机械，\n分断走半导体。\n\n高压渗透率\n22% 升至 27.3%。",
         "用在哪", "储能、轨交、船舶、\n中高压直流主轴。"),
        ("固态式", RED, "微秒级",
         "全部用功率\n半导体通断，\n无机械触点。\n\n无电弧、寿命长、\n可编程。",
         "用在哪", "800V 算力中心、\n超充——唯一胜任。"),
    ], y=0.215, h=0.500, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_三条技术路线")


def fig3():
    fig, ax = page(
        "国产化要分两层看",
        "混着说会得出相反的错觉",
        source="来源：三个皮匠报告 2026 引中船 704 所、中电普瑞、南瑞继保公开信息。",
        punch="中低压已成规模，高压是三个点，不是一条面。",
        foot="说明：份额为全球出货量占比与高端市场份额，口径不同不可相加。")

    kpi_row(ax, [
        ("中低压国产", "45.1%", "全球出货占比，已达规模", TEAL),
        ("高端三家", "33—36%", "ABB / 西门子 / 伊顿", RED),
        ("全球能做高压", "数十家", "完整研发与试验能力", SLATE),
    ], x0=0.050, y=0.640, w_each=0.285, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.290, LIGHT, face=PALE)
    ax.text(0.068, 0.562, "高压的三个「点」，不是「面」", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.544, 0.544], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("10 千伏", "中船 704 所船用产品，全球首台。"),
        ("30 千伏", "中电普瑞，完成国家重点研发项目验收并投运。"),
        ("500 千伏", "南瑞继保有源谐振型，器件用量与占地指标领先。"),
        ("差在哪", "不是样机参数，是挂网运行业绩、故障开断记录、标准话语权。"),
    ]
    y = 0.512
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.046

    save(fig, "图3_国产化两层")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
