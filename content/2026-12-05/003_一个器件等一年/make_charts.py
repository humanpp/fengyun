# -*- coding: utf-8 -*-
"""《IGBT 交期拉到 52 周，电动车也得排队》配套图表

事实口径（富昌电子 11 月市场报告，经与非网 2026-12 报道）：
  · 英飞凌 IGBT 14—52 周；安森美 IGBT 15—52 周以上；ST 高压 MOSFET 15—52 周以上。
  · 罗姆高压 MOSFET 12—26 周；宽带隙 23—27 周。
  · IGBT 多用 8 英寸甚至 6 英寸线，新增投资有限。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "五项交期，顶到一年",
        "功率器件最长交货周期（周）",
        source="来源：富昌电子 11 月市场状况报告，经与非网 2026-12 报道。",
        punch="52 周，就是整整一年。",
        foot="说明：区间取上限，不代表所有型号、所有客户都需等满。")

    hbars(ax, [
        ("英飞凌 IGBT", 52, RED),
        ("安森美 IGBT", 52, RED),
        ("ST 高压 MOSFET", 52, SLATE),
        ("Diodes RETS", 52, SLATE),
        ("英飞凌 低压 MOSFET", 52, NAVY),
        ("罗姆 高压 MOSFET", 26, TEAL),
    ], x_right=0.800, y_top=0.755, step=0.088, bar_h=0.056,
        value_fmt="{} 周", label_size=8.4, value_size=9.2, scale=52)

    save(fig, "图1_交期阶梯")


def fig2():
    fig, ax = page(
        "产能被挪走了",
        "为什么「老器件」反而缺",
        source="来源：与非网 2026-12；台积电、三星公开的产能规划报道。",
        punch="不是做不出来，是没人愿意为它扩产。",
        foot="说明：晶圆尺寸为行业通行工艺口径。")

    flow(ax, [
        ("12 英寸优先", "先进制程\n卖得贵得多", SLATE),
        ("6/8 英寸收缩", "成熟产能\n投资有限", RED),
        ("老器件不增", "IGBT 只能\n在 8 英寸线做", NAVY),
        ("交期拉长", "最长 52 周\n价格同步上行", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "IGBT 的三个电压档，覆盖十几个行业", fontsize=8.6,
            color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("低压", "600V 以下：变频白电、新能源汽车零部件。"),
        ("中压", "600—1200V：工业控制、新能源汽车主驱。"),
        ("高压", "1700—6500V：轨道交通、电网。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.146, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_产能去哪了")


def fig3():
    fig, ax = page(
        "三个需求，挤一条线",
        "AI、车、储能同时要货",
        source="来源：搜狐网 2026-12 拆解报道；与非网 2026-12。",
        punch="最不起眼的环节，往往最卡脖子。",
        foot="说明：三条需求为定性归纳，未做份额拆分。")

    columns(ax, [
        ("需求一", RED, "AI 数据中心",
         "· 高压电源架构落地\n"
         "· 供电功率密度跃升\n"
         "· 高压 MOS、IGBT、SiC\n"
         "· 电源业务营收倍增",
         "特点", "增量最猛\n也最不敏感价格"),
        ("需求二", NAVY, "新能源车",
         "· 车规 IGBT 模块\n"
         "· 订单持续攀升\n"
         "· 认证周期长\n"
         "· 定点后难换供应商",
         "特点", "刚性最强\n替代最慢"),
        ("需求三", TEAL, "储能与光伏",
         "· 大型储能系统\n"
         "· 光伏逆变器\n"
         "· 今年同步扩产\n"
         "· 需求稳且量大",
         "特点", "量最大\n议价最弱"),
    ], y=0.355, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三个需求")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
