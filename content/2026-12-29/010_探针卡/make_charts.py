# -*- coding: utf-8 -*-
"""《探针卡交期18到20周：AI芯片出厂前先堵在测试》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "AI 芯片测试：交期、利润与产能",
        source="来源：Weekly Silicon、爱德万、CINNO（2026-12）。",
        punch="探针卡交期 18—20 周，测试机排队。",
        foot="说明：交期为供应链媒体口径；净利为爱德万 2026 财年预期。")

    kpi_row(ax, [
        ("高端探针卡交期", "18—20 周+", "测试基板、测试座同样短缺", RED),
        ("爱德万净利预期", "7,415 亿日元", "较 7 月预期上调 12%", NAVY),
        ("泰瑞达半导体业务", "+73%", "2026 年预计营收增速", RED),
        ("SoC 测试机产能", "5,000 台/年+", "目标 1 万台/年提前实现", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么 AI 芯片测试又慢又缺", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("测试量大", "晶体管多、测试向量长；HBM 堆叠要先测 KGD，封装后再测"),
        ("发热", "AI 芯片功耗上千瓦，测试座、探针卡要承受热冲击"),
        ("定制件", "探针卡按焊盘布局定制，一款芯片改几轮，交期 18—20 周"),
        ("排队", "封测厂测试产能利用率 90%+，测试机、测试座都在排队"),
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
        "测试设备增速",
        "2026 年测试/检测设备厂半导体业务营收预期增速（%）",
        source="来源：CINNO Research（2026-12）。",
        punch="泰瑞达 +73%，爱德万 +60%，KLA +24%。",
        foot="说明：为研究机构预测值，非公司正式指引。")

    vbars(ax, [
        ("泰瑞达", 73, RED),
        ("爱德万", 60, RED),
        ("KLA", 24, NAVY),
    ], x0=0.060, base_y=0.385, max_h=0.275, width=0.200, gap=0.140,
        scale=80.0, label_size=7.8, value_size=10.5, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "测试设备成了 AI 芯片链上增速最快的一环之一",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "KLA 先进封装制程控制业务约 11 亿美元、同比 +70%；爱德万净利预期上调 12%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_测试设备增速")


def fig3():
    fig, ax = page(
        "三层账",
        "测试这条链：测试机、探针卡、封测服务",
        source="来源：Weekly Silicon、爱德万、CINNO（2026-12）。",
        punch="缺的不是机器，是和芯片对得上的接口。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("测试机", NAVY, "排队等产能",
         "爱德万 SoC\n测试机年产能\n超 5,000 台、\n目标 1 万台；\n泰瑞达、KLA\n增速 73%、\n24%；\n高阶测试设备\n交期长达\n一年。",
         "状态", "扩产受零件限"),
        ("探针卡/测试座", RED, "定制件",
         "高端探针卡、\n测试基板、\n测试座短缺；\n关键部件\n交期 18—20\n周以上；\n测试界面\n涨价；\n按芯片定制。",
         "状态", "最紧的一环"),
        ("测试服务", TEAL, "满产",
         "封测厂测试\n产能利用率\n90%+；\n测试时间变长，\n订单外溢；\n矽格与信骅\n建 SLT 线；\n福雷仁武\n扩测试厂。",
         "状态", "接外溢订单"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
