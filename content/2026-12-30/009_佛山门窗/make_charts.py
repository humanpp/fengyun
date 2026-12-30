# -*- coding: utf-8 -*-
"""《全国高端定制门窗三成半在佛山，2800家厂遇上澳洲反倾销》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars, hbars)


def fig1():
    fig, ax = page(
        "四个数",
        "佛山门窗：一个靠定制撑起来的产业带",
        source="来源：中国经济时报（2026-12-23）。",
        punch="2800 家主体、312.56 亿元产值、全国高端 35%。",
        foot="说明：以南海区为核心的集群整体口径，含上下游。")

    kpi_row(ax, [
        ("产业链市场主体", "2800 多家", "核心企业 165 家", NAVY),
        ("2025 年总产值", "312.56 亿元", "全国高端定制市占率超 35%", RED),
        ("全国头部品牌", "约九成在佛山", "出口 60 多个国家和地区", TEAL),
        ("澳洲反倾销会议", "近 40 家企业", "2026-12-23 在南海召开", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "两头挤：国内与海外", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("国内", "11 月房屋竣工累计面积同比 -36.18%，门窗是后周期"),
        ("出口", "60 多国，其中澳大利亚发起反倾销、反补贴调查"),
        ("配套", "密封胶条、五金、铝材跟着订单波动和税率变化"),
        ("门槛", "澳标认证、性能检测、成本核算都要重新做"),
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
        "竣工降幅",
        "房屋竣工面积累计同比降幅（%）",
        source="来源：第一创业期货/行业数据（2026-12-29）。",
        punch="10 月 -39.10%，11 月 -36.18%。",
        foot="说明：为累计同比降幅，纵轴数值越长表示降幅越大。")

    hbars(ax, [
        ("1—10 月累计", 39.10, RED),
        ("1—11 月累计", 36.18, SLATE),
    ], x_right=0.860, y_top=0.720, step=0.110, bar_h=0.075,
        scale=50.0, value_fmt="{:.2f}", label_size=8.0, value_size=9.2)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.417, "11 月竣工累计 28475 万平方米，同比降 36.18%",
            fontsize=8.2, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.368, "降幅比 10 月收窄 2.92 个百分点，但仍是三成多的负增长。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.320, "门窗是地产后周期：楼交付、装修，才装窗。竣工少，订单就少。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_竣工降幅")


def fig3():
    fig, ax = page(
        "三层账",
        "佛山门窗这条链：配套、门窗厂、市场",
        source="来源：公开报道（2026-12）。",
        punch="两头受挤，价格和认证是两道门槛。",
        foot="说明：为产业链分工梳理，不指向具体企业或买卖判断。")

    columns(ax, [
        ("配套", NAVY, "跟着波动",
         "铝型材、五金、\n密封胶条、玻璃；\n半小时配套圈；\n新款一周出样；\n订单一波动，\n配套企业\n先感受到；\n铝型材价格\n也在跌。",
         "卡点", "依附整车厂"),
        ("门窗厂", RED, "两头受挤",
         "2800 家主体、\n165 家核心；\n九成头部品牌\n在佛山；\n高端定制\n市占率 35%；\n国内竣工降、\n出口被反倾销；\n多地同质化。",
         "卡点", "同质化竞争"),
        ("市场", TEAL, "两个方向",
         "国内：竣工\n-36.18%；\n出口 60 多国；\n澳洲反倾销、\n反补贴调查\n部分仍在走；\n解决之道：\n认证、标准、\n品牌、海外产能。",
         "结果", "向高端走"),
    ], y=0.270, h=0.500, x0=0.045, gap=0.017, w=0.288)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done")
