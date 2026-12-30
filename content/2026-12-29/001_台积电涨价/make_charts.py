# -*- coding: utf-8 -*-
"""《台积电2027年再涨5%到10%：2纳米排到2028年》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "台积电 2027：涨价与排队",
        source="来源：财联社、智通财经、Counterpoint（2026-12-28/29）。",
        punch="先进制程涨 5%—10%，2 纳米排队到 2028 年。",
        foot="说明：涨幅为市场消息口径，公司未确认；订单排期为媒体报道。")

    kpi_row(ax, [
        ("2027 先进制程涨幅", "5%—10%", "按客户、制程、采购量分档", RED),
        ("2 纳米订单排期", "2028 年后", "英伟达、Meta 争抢产能", NAVY),
        ("2026 资本支出", "600—640 亿美元", "前三季已花 406.4 亿美元", SLATE),
        ("三季度 Foundry 2.0", "1,094 亿美元", "同比 +31.5%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么能连续四年涨价：三件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("需求", "AI 芯片都往 2 纳米、3 纳米挤，客户排队到 2028 年后"),
        ("供给", "先进制程产能全球只有少数几家，新厂从建到量产要两年"),
        ("成本", "设备、材料、海外建厂成本上升，公司要维持毛利"),
        ("定价", "董事长：晶圆价格要回归合理价值，但不会短期暴涨"),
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
        "2026 年第三季度全球晶圆代工 2.0 同比增速（%）",
        source="来源：Counterpoint Research（2026-12-27/28）。",
        punch="台积电 +41%，纯代工 +36%，封测 +30%。",
        foot="说明：Foundry 2.0 含纯晶圆代工、非存储 IDM、委外封测与光掩模等。")

    vbars(ax, [
        ("台积电", 41, RED),
        ("纯晶圆代工", 36, NAVY),
        ("委外封测", 30, TEAL),
    ], x0=0.060, base_y=0.385, max_h=0.275, width=0.200, gap=0.140,
        scale=50.0, label_size=7.8, value_size=10.5, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "三季度 Foundry 2.0 合计 1,094 亿美元，同比 +31.5%",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "台积电一家 467 亿美元、占纯代工约 75%；剔除台积电，其余厂商增速 22%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_晶圆代工增速")


def fig3():
    fig, ax = page(
        "三层账",
        "先进制程这条链：晶圆、封装、客户",
        source="来源：Counterpoint、公开报道（2026-12-28/29）。",
        punch="客户多付的 5%—10%，买的是早一年上市。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("晶圆", NAVY, "涨 5%—10%",
         "2 纳米、A16\n等先进制程；\n2027 年调价\n5%—10%；\n2 纳米产能\n2027 年翻倍\n以上；\n客户排队到\n2028 年后。",
         "卡点", "产能与时间"),
        ("封装", RED, "扩产 80%",
         "CoWoS、SoIC\n与面板级封装；\n2026 年全球\n先进封装产能\n预计增长 80%；\n日月光三季度\n营收 +42%；\n设备采购到\n2027 上半年。",
         "卡点", "先进封装"),
        ("客户", TEAL, "抢产能",
         "英伟达、Meta\n等 AI 芯片\n客户；\n2 纳米设计\n改版、排队；\n成本沿 BOM\n传到服务器、\n手机、云服务。",
         "结果", "成本下传"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
