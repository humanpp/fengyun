# -*- coding: utf-8 -*-
"""
《60% 的采购承诺：钠电池终于有人兜底了》配套图表

事实口径（湖北日报、海融网、腾讯新闻 2026-11-28）：
  · 容百仙桃钠电正极一期 5 万吨开工，总投资 47.23 亿元，总规划 30 万吨、2028 达产。
  · 容百为宁德钠电正极粉料第一供应商，宁德承诺年采购不低于其钠电正极总量 60%。
  · 宁德钠新电芯：175Wh/kg；-40℃ 容量保持 >90%；储能循环 15000 次。
  · 2026-04 与海博思创签三年 60GWh 钠电储能合作，全年出货预计破 1GWh。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "一个承诺，把循环转了起来",
        "正极厂敢扩产，是因为有人包销",
        source="来源：湖北日报、海融网 2026-11-28。具体条款（价格机制、违约责任）未披露。",
        punch="新技术产业化，最难的不是技术，是「第一个敢投钱的人」。",
        foot="事实来源：一期 5 万吨、总投资 47.23 亿元、总规划 30 万吨；"
             "宁德承诺年采购不低于其钠电正极总量 60%。")

    flow(ax, [
        ("采购承诺", "不低于总量 60%\n需求变确定", NAVY),
        ("敢建产线", "5 万吨一期开工\n47.23 亿元", TEAL),
        ("规模上来", "单位成本下降\n经济性改善", SLATE),
        ("需求再扩大", "更多场景愿意用\n循环转起来", RED),
    ], y=0.590, x0=0.045, w=0.200, h=0.140, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "过去卡在哪", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.412, "正极产线投资大、专用性强——一条钠电正极线，改不了做锂电正极。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "所以材料厂最怕的不是技术，是「建好了没人买」。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "这是钠电过去两年「雷声大、雨点小」的根本原因。",
            fontsize=8.0, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_六十的承诺")


def fig2():
    fig, ax = page(
        "三个数字，对应三个场景",
        "量产电芯的公布参数，不是实验室数据",
        source="来源：宁德钠新电芯公布参数（经腾讯新闻 2026-11-28 转述）。"
               "实验电芯 211Wh/kg 不在此图，与量产有差距。",
        punch="它不是「更强」，是「够用」，而且便宜。",
        foot="说明：参数为厂商公布口径，实际表现取决于具体型号与工况。")

    rows = [
        ("能量密度", "175 Wh/kg", "接近磷酸铁锂，但未超过——够用，不是更强", NAVY),
        ("低温性能", "-40℃ 保持 >90%", "锂电池低温衰减明显，这是钠电的真优势", TEAL),
        ("循环寿命", "15,000 次", "一天一充一放可用约四十年，适合固定式储能", RED),
    ]
    y = 0.700
    for name, value, note, color in rows:
        card(ax, 0.045, y - 0.100, 0.900, 0.115, color, lw=1.2)
        ax.text(0.070, y - 0.042, name, fontsize=8.4, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.215, y - 0.042, value, fontsize=11.0, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.455, y - 0.042, note, fontsize=7.4, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.125

    card(ax, 0.045, 0.240, 0.900, 0.085, LIGHT, face=PALE)
    ax.text(0.068, 0.298, "最大的变量还是锂价：锂价低的时候，钠电的成本优势就没了。",
            fontsize=8.0, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.262, "所以钠电的推进是两条腿走路：技术进步降成本，等锂价回到合理区间。",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图2_钠电的三个数字")


def fig3():
    fig, ax = page(
        "钠电的位置：补位，不是替代",
        "它抢的不是锂电的主流市场",
        source="来源：基于公开信息的产业分析。",
        punch="抢的是锂电「做起来不划算」的那部分市场。",
        foot="说明：本图为市场定位的定性分析，不含具体份额预测。")

    columns(ax, [
        ("钠电更适合", NAVY, "三个具体场景",
         "· 低温：北方、高寒地区的储能与两轮车\n"
         "· 长时储能：对能量密度不敏感\n"
         "· 成本敏感：两轮车、低速车、备用电源\n"
         "· 循环寿命长，全生命周期成本低",
         "边界", "不追求最高能量密度，\n追求够用与便宜。"),
        ("锂电仍然更强", TEAL, "主流市场未被撼动",
         "· 乘用车：对能量密度敏感\n"
         "· 产业链成熟，供应稳定\n"
         "· 快充、低温性能持续改善\n"
         "· 成本也在下降",
         "边界", "如果锂电进步够快，\n钠电的性价比窗口会被压缩。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图3_钠电的位置")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
