# -*- coding: utf-8 -*-
"""《全球电动车电池，中国七家拿走 73.6%》配套图表

事实口径（SNE Research 2026-12-02，1—10 月）：
  · 全球装车 1142.4GWh，同比 +21.4%。
  · 宁德 438.7GWh / 38.4%；比亚迪 178.2GWh / 15.6%。
  · 中国七家合计 73.6%；韩系三家 12.0%；宁德海外份额 33.7%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "十块电池，七块三",
        "2026 年 1—10 月全球动力电池份额（%）",
        source="来源：SNE Research 2026-12-02 发布。",
        punch="前十榜单里，七家中国企业合计 73.6%。",
        foot="说明：装车量口径，与出货量、产量口径不同。")

    hbars(ax, [
        ("中国七家合计", 73.6, RED),
        ("宁德时代", 38.4, NAVY),
        ("比亚迪", 15.6, NAVY),
        ("韩系三家合计", 12.0, SLATE),
        ("宁德海外份额", 33.7, TEAL),
    ], x_right=0.800, y_top=0.770, step=0.066, bar_h=0.052,
        value_fmt="{:.1f}%", label_size=8.4, value_size=9.4, scale=73.6)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "份额背后的三个变化", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("宁德 +0.6 个点", "在 38.4% 的基数上还在涨，增量来自海外。"),
        ("韩系 -4.0 个点", "三元路线、欧美客户、美国市场三重错位。"),
        ("规模 1142.4GWh", "同比 +21.4%，蛋糕在变大。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.220, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_七成三")


def fig2():
    fig, ax = page(
        "韩系的三个错位",
        "4 个百分点是三年掉下来的",
        source="来源：SNE Research 2026-12-02；中汽协/Wind 数据。",
        punch="增量在哪里，份额就往哪里走。",
        foot="说明：三条原因为公开信息归纳，未做权重拆分。")

    flow(ax, [
        ("路线错位", "主推三元\n铁锂只占一成多", RED),
        ("客户错位", "绑欧美车企\n增量在中国", NAVY),
        ("市场错位", "押美国 9.7%\n蛋糕没变大", SLATE),
        ("份额下滑", "三家合计 12.0%\n同比 -4.0 点", GRAY),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "路线是怎么分出来的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("国内装车", "1—9 月 576GWh，同比 +17%；宁德 44%、比亚迪 18%。"),
        ("路线占比", "磷酸铁锂 85%，三元只剩 14%。"),
        ("储能增速", "2026 年全球储能 +47%，动力 +22%，储能几乎全用铁锂。"),
        ("出口结构", "欧盟占比 43.1%，美国萎缩至 9.7%。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_三层原因")


def fig3():
    fig, ax = page(
        "赢在三件具体的事",
        "不是更强，是选对、复用、快",
        source="来源：GGII、东吴证券等机构统计，2026-12 行业研究。",
        punch="份额靠产能换，产能靠资本开支。",
        foot="说明：三件事为公开信息归纳。")

    columns(ax, [
        ("第一件", NAVY, "路线选对了",
         "· 铁锂成本低\n"
         "· 循环寿命长\n"
         "· 热稳定性好\n"
         "· 安全国标抬高门槛\n"
         "· 结构创新补密度",
         "结果", "国内装车\n占到 85%\n三元退到 14%"),
        ("第二件", RED, "产能能复用",
         "· 储能 95% 用铁锂\n"
         "· 动力储能同体系\n"
         "· 车用淡季储能接\n"
         "· 储能淡季车用补\n"
         "· 韩系没有这条线",
         "结果", "储能增速 47%\n比动力快\n一倍多"),
        ("第三件", TEAL, "迭代跟得上",
         "· 314 到 500Ah\n"
         "· 产品周期 1—1.5 年\n"
         "· 产线周期 12—18 个月\n"
         "· 设备材料同节拍\n"
         "· 集群密度够高",
         "结果", "换代和建线\n几乎同步\n别人跟不上"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三件事")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
