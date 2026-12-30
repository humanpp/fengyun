# -*- coding: utf-8 -*-
"""《净利涨13倍，这家电路板厂却多掏了2.59亿买铜球和金盐》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "四个数",
        "金禄电子：2026 年三季报里的两组数",
        source="来源：金禄电子投资者关系记录（2026-12-28）、三季报。",
        punch="利润涨 13 倍，现金多垫 2.59 亿。",
        foot="说明：订单金额、订单均价为在手订单口径，不等同于已确认收入。")

    kpi_row(ax, [
        ("三季度营收", "10.61 亿", "同比 +101.11%", NAVY),
        ("三季度归母净利", "1.3 亿", "同比 +1329.92%", RED),
        ("前三季订单均价", "+55%", "订单金额同比 +112%", SLATE),
        ("贵金属多付现金", "2.59 亿", "铜球、金盐、锡条、锡球", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "利润为什么涨、现金为什么紧", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("量", "前三季度承接订单金额同比 +112%，产能满负荷"),
        ("价", "订单均价 +55%；覆铜板、半固化片涨价传导，产品结构升级"),
        ("利", "新线投产摊薄固定成本，毛利率提升，去年基数低"),
        ("现金", "铜球、金盐、锡条涨价且用量增加，现金采购多花逾 2.59 亿元"),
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
        "增速对比",
        "金禄电子 2026 年第三季度同比增速（%）",
        source="来源：金禄电子 2026 年三季报。",
        punch="利润增速是营收增速的 13 倍。",
        foot="说明：为单季度同比增速，基数效应明显。")

    vbars(ax, [
        ("营业收入", 101.11, NAVY),
        ("归母净利润", 1329.92, RED),
    ], x0=0.230, base_y=0.385, max_h=0.275, width=0.210, gap=0.180,
        scale=1400.0, label_size=8.6, value_size=11.0, unit="%")

    card(ax, 0.045, 0.180, 0.900, 0.110, LIGHT, face=PALE)
    ax.text(0.068, 0.263, "扣非净利同比 +1693.07%，经营现金流却同比 -19.28%",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.220, "利润表好看，现金流量表吃紧：垫出去的钱变成了铜球、金盐、锡条和应收账款。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_营收与利润")


def fig3():
    fig, ax = page(
        "三层账",
        "电路板这条链：耗材、电路板、客户",
        source="来源：金禄电子公开交流（2026-12-28）。",
        punch="订单是营收，耗材是现金。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("上游", NAVY, "耗材与板材",
         "铜球、金盐、\n锡条、锡球；\n覆铜板、\n半固化片；\n铜、金、锡\n价格高位；\n现金采购、\n涨价快。",
         "压力", "现金先垫"),
        ("中游", RED, "电路板厂",
         "汽车板是\n基本盘；\nAI 电源板、\n服务器 CPU\n板、连接器\n板在拓展；\n订单量价\n齐升；\n新线投产。",
         "变化", "量价齐升"),
        ("下游", TEAL, "客户",
         "汽车厂、\n服务器厂、\n云厂商；\n账期长；\n对保供客户\n可提前收\n资金支持；\nAI 电源板\n验证周期长。",
         "门槛", "验证与账期"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
