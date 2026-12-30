# -*- coding: utf-8 -*-
"""《机柜里不全是光：224G高速铜缆半年卖了6.31亿》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "高速铜缆：2026 年上半年成绩单",
        source="来源：沃尔核材 2026 年半年报、公开交流（2026-12）。",
        punch="高速线增速 35.44%，跑在整体前面。",
        foot="说明：为上市公司披露口径；高速通信线属通信线缆业务的一部分。")

    kpi_row(ax, [
        ("通信线缆收入", "15.52 亿", "上半年，同比 +24.55%", NAVY),
        ("高速通信线", "6.31 亿", "上半年，同比 +35.44%", RED),
        ("已量产规格", "224G", "单通道，稳定量产、占比较高", SLATE),
        ("下一代规格", "448G", "尚未到大批量生产阶段", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "机柜里为什么还离不开铜：三个硬优势", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("距离", "机柜内、相邻机柜几米内，铜缆比光模块便宜很多"),
        ("功耗", "不用两端加光电转换，整柜功耗和故障点都更少"),
        ("时延", "电信号直接传输，延迟低；坏了也方便更换"),
        ("用量", "AI 机柜 GPU、交换芯片更密，铜缆条数成倍增加"),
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
        "三个增速",
        "2026 年相关业务同比增速（%）",
        source="来源：沃尔核材半年报、2026 年三季报公开数据。",
        punch="高速线跑得比整体快，整体跑得比利润快。",
        foot="说明：线缆业务为上半年数据；营收为前三季度数据，口径不同，仅示意。")

    vbars(ax, [
        ("高速通信线\n上半年", 35.44, RED),
        ("通信线缆\n上半年", 24.55, NAVY),
        ("公司营收\n前三季度", 22.34, TEAL),
    ], x0=0.140, base_y=0.385, max_h=0.275, width=0.200, gap=0.150,
        scale=40.0, label_size=7.6, value_size=10.5, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "收入涨得比利润快：原料、产能爬坡、研发都在吃掉一部分毛利",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "前三季度公司营收 74.41 亿元（+22.34%），净利润 8.78 亿元（+6.77%）。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_营收增速")


def fig3():
    fig, ax = page(
        "三层账",
        "高速铜缆：材料、线缆、连接器",
        source="来源：沃尔核材公开交流（2026-12）、公开资料。",
        punch="客户换供应商的成本，比线缆本身的价格高。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("上游", NAVY, "材料设备",
         "铜杆、绝缘料、\n发泡材料、\n屏蔽材料；\n发泡芯线挤出\n设备是扩产\n关键，交期\n长、调试慢。",
         "卡点", "材料与设备"),
        ("中游", RED, "线缆",
         "高速通信线、\n组件；\n224G 稳定\n量产，\n448G 尚未\n大批量；\n按客户订单\n统筹产能。",
         "门槛", "认证与良率"),
        ("下游", TEAL, "连接器",
         "安费诺、莫仕、\n泰科等连接\n器厂，再到\n服务器、\n交换机厂；\n客户关系深、\n切换成本高。",
         "格局", "国际厂主导"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
