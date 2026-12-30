# -*- coding: utf-8 -*-
"""《锂价跌破8.7万，锰酸锂反而涨300元：35%的货谁买》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "12 月 25 日锰酸锂报价与成本",
        source="来源：长江有色金属网（2026-12-25）、生意社（2026-12-25）。",
        punch="跌价周期里的 300 元。",
        foot="说明：价格为长江有色金属网综合均价口径。")

    kpi_row(ax, [
        ("动力型锰酸锂", "42,550 元", "元/吨，上调 300 元", RED),
        ("容量型锰酸锂", "39,550 元", "元/吨，上调 300 元", NAVY),
        ("改性高端渗透率", "35%", "2026 年内高端改性产品占比", TEAL),
        ("电解锰", "18,700 元", "元/吨，成本支撑企稳", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "同一天，锂电材料谁在跌、谁在涨", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("锂盐", "电池级碳酸锂现货均价 91,000 元/吨（-2,000 元），六氟、电解液持平"),
        ("正极", "磷酸铁锂动力 43,100 元/吨持平；锰酸锂动力型、容量型各涨 300 元"),
        ("需求", "储能电站、通信基站、工业工具、混动辅助电池订单放量"),
        ("供给", "头部开工率 70% 以上，高端改性产能释放偏慢，优质货源偏紧"),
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
        "谁涨谁平",
        "12 月 25 日锂电材料报价（元/吨）",
        source="来源：长江有色金属网（2026-12-25）。",
        punch="碳酸锂跌 2,580 元，锰酸锂涨 300 元。",
        foot="说明：碳酸锂为期货主力合约，其余为现货综合均价。")

    vbars(ax, [
        ("碳酸锂期货", 86580, NAVY),
        ("六氟磷酸锂", 68000, SLATE),
        ("磷酸铁锂", 43100, GRAY),
        ("锰酸锂", 42550, RED),
    ], x0=0.090, base_y=0.385, max_h=0.275, width=0.150, gap=0.080,
        scale=86580.0, label_size=8.4, value_size=11.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "碳酸锂期货 86,580 元/吨（-2,580）；磷酸铁锂、六氟磷酸锂持平；只有锰酸锂涨 300 元",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "锰酸锂电解液 22,500 元/吨、磷酸铁锂电解液 26,650 元/吨，均持平。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_谁涨谁平")


def fig3():
    fig, ax = page(
        "三层账",
        "锰酸锂这 300 元，来自成本、供给还是需求",
        source="来源：长江有色金属网（2026-12-25）。",
        punch="涨的是能进高端场景的那 35%。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("成本", NAVY, "18,700 元",
         "电解锰均价\n18,700 元/吨\n企稳；碳酸锂\n期货 86,580\n元/吨，跌\n2,580 元；\n锂盐跌、锰价\n稳，成本一升\n一降。",
         "锰稳锂跌", "成本端不塌"),
        ("供给", RED, "70% 以上",
         "头部企业开工\n率 70% 以上；\n高端改性产能\n释放偏慢；\n优质货源偏紧；\n改性高端产品\n年内渗透率\n35%。",
         "高端偏紧", "扩产跟不上"),
        ("需求", TEAL, "4 个场景",
         "储能电站、通信\n基站备用电源、\n高功率工业工具、\n混动辅助电池\n订单放量；\n磷酸铁锂、六氟\n磷酸锂报价持平，\n没有跟涨。",
         "场景集中", "只买高端"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
