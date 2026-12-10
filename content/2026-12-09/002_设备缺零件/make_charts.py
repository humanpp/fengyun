# -*- coding: utf-8 -*-
"""《850 亿订单交不出货，卡在一个小小的阀门上》配套图表

事实口径：
  · 北方华创在手订单约 850 亿元，因缺 MFC、特殊钢、传感器等难以交付。
  · SEMI：2026 全球设备 1659 亿美元 +23.2%；中国大陆 Q3 出货 169.5 亿美元。
  · 国产化率 2021 年 8% → 2025 年 23.2% → 2030 年 39%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, hbars, vbars)


def fig1():
    fig, ax = page(
        "订单不缺，货交不出",
        "设备行业的四个关键数",
        source="来源：界面新闻 2026-12；SEMI；中信建投 2026-12-08。",
        punch="订单是「能不能卖」，交付是「能不能收钱」。",
        foot="说明：订单金额为公司披露口径，实际交付受零部件供应影响。")

    kpi_row(ax, [
        ("在手订单", "850 亿元", "一家设备龙头", RED),
        ("2026 全球设备", "1659 亿美元", "同比 +23.2%", NAVY),
        ("大陆 Q3 出货", "169.5 亿美元", "环比 +42%", TEAL),
        ("台积电资本开支", "600—640 亿", "美元，上调约 15%", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "卡住的四类零件", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("质量流量控制器", "控制气体流量，误差要压到百分之一以内。"),
        ("静电吸盘与陶瓷件", "真空腔里吸住晶圆，还要导热、耐等离子腐蚀。"),
        ("射频电源", "激发等离子体，宽频段稳定输出。"),
        ("阀门管路与气路箱", "高洁净、高腐蚀、高频开关，密封一错就污染腔体。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.212, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图1_订单与交付")


def fig2():
    fig, ax = page(
        "越不起眼，越卡得住",
        "三类零件的难点与周期",
        source="来源：行业公开资料与券商研报汇总，2026-12。",
        punch="缺一个，整台几千万的设备就出不了厂。",
        foot="说明：认证周期为行业通行量级，不同客户与品类差异较大。")

    columns(ax, [
        ("第一类", RED, "流量与真空",
         "· 质量流量控制器\n"
         "· 精度要求百分之一内\n"
         "· 核心是流量传感器\n"
         "· 全球少数几家能做\n"
         "· 交期已拉到一年以上",
         "难在", "传感器\n与闭环控制\n不是组装活"),
        ("第二类", NAVY, "材料与表面",
         "· 静电吸盘、陶瓷件\n"
         "· 精密烧结加镀膜\n"
         "· 平整度与导热性\n"
         "· 耐等离子体腐蚀\n"
         "· 一项不达标整片报废",
         "难在", "材料配方\n靠几十年数据\n买设备买不到"),
        ("第三类", TEAL, "电源与控制",
         "· 射频电源\n"
         "· 宽频段稳定输出\n"
         "· 功率波动要小\n"
         "· 核心是功率器件\n"
         "· 看着简单做着极难",
         "难在", "小批量多品种\n大厂看不上\n小厂做不了"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_三类卡点")


def fig3():
    fig, ax = page(
        "整机追上来了，零件还在后面",
        "中国半导体设备国产化率（%）",
        source="来源：Yole 口径，经国联民生证券 2026-12 引述。",
        punch="整机 23.2%，零件的国产化率通常更低。",
        foot="说明：国产化率按金额口径测算，不同机构结果差异较大。")

    hbars(ax, [
        ("2030 年（预计）", 39.0, RED),
        ("2025 年", 23.2, NAVY),
        ("2021 年", 8.0, GRAY),
    ], x_right=0.800, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}%", label_size=9.0, value_size=11.0, scale=39.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "分环节看，差距很大", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("追得快的", "CMP、薄膜沉积、刻蚀、清洗，技术路线清晰、验证在推进。"),
        ("追得慢的", "光刻、高端量测与检测，国际厂商优势仍然明显。"),
        ("最靠后的", "零部件：整机可以买件组装，零件要一家家过认证。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.160, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_国产化率")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
