# -*- coding: utf-8 -*-
"""《储能电站着火，最先报警的不是电池》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns)


def fig1():
    fig, ax = page(
        "热失控的顺序",
        "先产气，后冒烟，再爆燃",
        source="来源：GB/T 42288、行业技术资料 2026。",
        punch="只装烟感，等于等火烧起来才报警。",
        foot="说明：时间差为行业经验口径，随电芯体系与包体结构变化。")

    kpi_row(ax, [
        ("气体预警阈值", "50 ppm", "到这就说明已泄压产气", RED),
        ("提前量", "十几分钟", "产气到冒烟之间", NAVY),
        ("探测参数", "4 类", "气体、温度、烟雾、压力", SLATE),
        ("灭火延时", "30 秒", "确认级后留给判断", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "链条上每一环对应一种探测器", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("产气", "电解液分解出氢气和一氧化碳｜气体探测器，最早"),
        ("冒烟", "温度继续升，隔膜收缩｜烟感，往往已见明火"),
        ("起火", "正极分解释放氧｜温感更晚，热失控已在扩散"),
        ("爆燃", "可燃气积聚到爆炸下限遇电弧｜先炸后烧"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.145, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_热失控的顺序")


def fig2():
    fig, ax = page(
        "三级联动",
        "单点报警只做预警，不直接灭火",
        source="来源：GB/T 51048—2025、GB/T 46261—2025；行业技术文档。",
        punch="“或”逻辑会误喷，误喷之后人会关掉自动。",
        foot="说明：分级设置与延时按设计文件执行，各项目参数不同。")

    columns(ax, [
        ("第一级", NAVY, "预警",
         "气体告警。\n\n跳开开关，\n关闭空调。\n\n启动防爆排风，\n推送运维。\n\n不灭火。",
         "动作", "排氢气，\n降低爆燃风险。"),
        ("第二级", TEAL, "确认",
         "气体 + 烟感\n复合报警。\n\n延时 30 秒。\n\nBMS 停机，\n切断充放电回路。",
         "关键", "两个不相关\n的信号\n同时异常。"),
        ("第三级", RED, "灭火",
         "延时结束仍满足\n条件。\n\n启动灭火介质。\n\n此时通风必须关，\n否则浓度保不住。",
         "顺序", "先关风，\n再喷放。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图2_三级联动")


def fig3():
    fig, ax = page(
        "两种灭火剂",
        "贵的那一种，贵在“不导电、不残留”",
        source="来源：行业技术资料 2026；GB/T 42288—2022。",
        punch="气体灭火只能扑明火，压不住电芯内部放热。",
        foot="说明：灭火介质选择需结合项目设计与消防验收要求。")

    columns(ax, [
        ("主流", RED, "全氟己酮",
         "绝缘、不导电。\n\n喷放后无残留，\n不腐蚀设备。\n\n灭电池火效果好。\n\n缺点是贵。",
         "适合", "Pack 级\n精准抑灭。"),
        ("备选", NAVY, "七氟丙烷",
         "便宜、成熟。\n\n灭深位火\n复燃风险高。\n\n通常要和水消防\n配合使用。",
         "注意", "扑了明火，\n电芯还在发热。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.440)

    save(fig, "图3_两种灭火剂")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
