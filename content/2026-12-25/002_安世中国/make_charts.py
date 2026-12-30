# -*- coding: utf-8 -*-
"""《一片12英寸晶圆顶两片8英寸，安世中国把芯片降价两成》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "一边涨价、一边降价的功率半导体",
        source="来源：元器件交易市场观察（2026 年第 52 周）、界面新闻（2026-12）。",
        punch="全行业涨价，安世中国把主流产品降了两成。",
        foot="说明：交期为渠道跟踪口径，毛利率为公司披露口径。")

    kpi_row(ax, [
        ("MOSFET 交期", "100 周+", "Vishay 部分料号（第 52 周）", RED),
        ("安世降价幅度", "10%—20%", "主流产品，8 月起", NAVY),
        ("12 英寸 : 8 英寸", "2.25 倍", "单片面积之比", SLATE),
        ("三季度毛利率", "22.95%", "一季度为 27.86%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么 2026 年功率器件突然紧了", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("需求", "AI 服务器功率器件价值量是传统服务器数倍，机柜电源用量成倍增加"),
        ("供给", "2026 年全球 8 英寸有效产能同比 -2.4%，利用率升到 85%—90%"),
        ("交期", "普通 MOSFET 从 8—12 周拉长到 30 周以上，车规 IGBT 到 40 周以上"),
        ("价格", "英飞凌、安森美、瑞萨、国内多家年内两轮调价，涨幅 10%—20%"),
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
        "尺寸账",
        "同样产出，硅片成本对比（元）",
        source="来源：界面新闻（2026-12，援引安世中国口径）。",
        punch="一片 12 英寸，比两片 8 英寸便宜约两千元。",
        foot="说明：为一片 12 英寸与两片 8 英寸的报价对比，不含良率与加工成本。")

    vbars(ax, [
        ("一片 12 英寸", 10000, NAVY),
        ("两片 8 英寸", 12000, RED),
    ], x0=0.230, base_y=0.385, max_h=0.275, width=0.240, gap=0.220,
        scale=14000.0, label_size=9.4, value_size=12.0, unit="")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "同面积产出：12 英寸约 1 万元，两片 8 英寸约 1.2 万元，省约 17%",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "叠加良率与电商直供，双极型综合成本比同行低约 10%，IGBT 低约 40%。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_尺寸账")


def fig3():
    fig, ax = page(
        "三层账",
        "同一轮景气，三种选择",
        source="来源：界面新闻、财通证券、上海证券报（2026-12）。",
        punch="有人吃“缺”，有人吃“省”。",
        foot="说明：为产业链分工描述，不指向具体企业。")

    columns(ax, [
        ("海外与同业", RED, "跟着涨",
         "英飞凌年内两轮\n调价 5%—15%、\n10%—20%；安森\n美第二轮；瑞萨\n2027 年 1 月生\n效；国内华润微、\n士兰微、扬杰、\n斯达涨 10%—20%。",
         "短缺价", "有产能就有\n涨价权。"),
        ("安世中国", NAVY, "反向降",
         "主流产品降\n10%—20%，电商\n高价值产品降\n30%；产能恢复\n到断供前 30%—\n40%；客户从海\n外七成转为国\n内六成。",
         "成本价", "用 12 英寸\n换回份额。"),
        ("下游客户", TEAL, "换供应",
         "车规占比从\n65% 降到 50%\n以上；工业、消\n费电子补位；AI\n服务器相关占\n两到三成；交期\n仍在 30—100\n周之间。",
         "窗口", "能等的是价格，\n等不起的是产线。"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
