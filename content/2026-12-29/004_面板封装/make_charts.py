# -*- coding: utf-8 -*-
"""《AI芯片太大，封装从圆变方：理论上多装125%》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "面板级封装：圆变方的账",
        source="来源：财联社（2026-12-28）、公开报道（2026-12）。",
        punch="面积只多 36%，理论封装数多 125%。",
        foot="说明：为理论测算，实际产出取决于良率、排布与封装尺寸。")

    kpi_row(ax, [
        ("加工面积增加", "36%", "圆形晶圆改方形面板", NAVY),
        ("理论上可容纳封装", "+125%", "同样面积、同样工艺", RED),
        ("日月光面板线", "310 毫米", "2027 年上半年投产", SLATE),
        ("台积电量产预期", "2028 年", "CoPoS，另有 2029 年观点", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么要把圆晶圆换成方形面板", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("浪费", "圆形晶圆边缘是边角料，芯片越大，边角料越多"),
        ("尺寸", "AI 芯片加 HBM 的封装面积膨胀，12 英寸晶圆切片数下降"),
        ("成本", "面板更大、更方，同样工艺能排更多封装单元"),
        ("材料", "玻璃基板 + TGV 打孔，面板厂的大尺寸加工能力派上用场"),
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
        "面积与封装数",
        "从圆形晶圆到方形面板：变化幅度（%）",
        source="来源：财联社（2026-12-28）。",
        punch="面积 +36%，封装数 +125%。",
        foot="说明：为理论测算，实际产出受良率、排布与封装尺寸影响。")

    vbars(ax, [
        ("加工面积", 36, NAVY),
        ("可容纳封装数", 125, RED),
    ], x0=0.200, base_y=0.385, max_h=0.275, width=0.220, gap=0.160,
        scale=140.0, label_size=8.6, value_size=11.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "同样工艺、同样设备，载体从圆变方，能切出的好芯片多一倍多",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "台积电、英特尔、三星、日月光都在布局，量产时间从 2027 到 2029 年不等。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_面积与封装数")


def fig3():
    fig, ax = page(
        "三层账",
        "面板级封装这条链：晶圆厂、封测、材料",
        source="来源：财联社、公开报道（2026-12）。",
        punch="未来三到五年，圆形与方形并存。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("晶圆厂", NAVY, "押注 CoPoS",
         "台积电：CoPoS\n供应链测试，\n2027 加大设备\n投资，2028 年\n前后量产；\n英特尔 EMIB-T\n明年量产爬坡；\n三星 PLP 线\n考虑扩第二条。",
         "节奏", "2028—2029"),
        ("封测", RED, "日月光先跑",
         "日月光 310\n毫米面板级\n封装线，\n2027 上半年\n投产；\n面板级封装\n是后道延伸，\n封测厂先交出\n商业化答卷。",
         "节奏", "2027 投产"),
        ("材料设备", TEAL, "玻璃基板",
         "玻璃基板、\nTGV 打孔、\n金属化；\n台积电携群创\n布局 TGV，\n与揖斐电合作；\n面板厂大尺寸\n加工能力\n成新变量。",
         "门槛", "良率与可靠性"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
