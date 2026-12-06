# -*- coding: utf-8 -*-
"""《钠电池还没比锂电便宜，先扛住了零下 40 度》配套图表

事实口径：
  · 2026Q1 钠电芯成本 0.35—0.40 元/Wh，与铁锂价差 0.1 元以内。
  · -40℃ 容量保持 >90%；铁锂 -20℃ 约 60%。
  · 循环突破 1 万次；热失控触发温度 300℃ 以上（铁锂约 200℃）。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "四个数字，说明它靠什么卖",
        "钠电池的四个关键参数",
        source="来源：行业研究汇总 2026-12；比亚迪公开测试信息。",
        punch="不便宜，但能用。",
        foot="说明：低温保持率受测试条件影响，不同结果有差异。")

    kpi_row(ax, [
        ("电芯成本", "0.35—0.40", "元/瓦时，与铁锂价差 0.1 元内", RED),
        ("零下 40℃", "90%", "容量保持率", NAVY),
        ("循环寿命", "1 万次", "以上，理论可达 1.5 万次", TEAL),
        ("热失控温度", "300℃", "以上，铁锂约 200℃", SLATE),
    ], x0=0.050, y=0.560, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.235, 0.900, 0.240, LIGHT, face="white")
    ax.text(0.068, 0.442, "跟磷酸铁锂比，差在哪、强在哪", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.424, 0.424], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("成本", "钠电 0.35—0.40，铁锂同区间，价差已收窄到 1 毛以内。"),
        ("低温", "钠电零下 40℃ 保持 90%；铁锂零下 20℃ 只剩六成。"),
        ("安全", "钠电热失控 300℃ 起，可 0V 运输；铁锂约 200℃。"),
        ("密度", "钠电 175—180Wh/kg，与铁锂重叠，远低于三元。"),
        ("资源", "钠占地壳 2.75%，是锂的 400 多倍，国内自给近 100%。"),
    ]
    y = 0.390
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.036

    save(fig, "图1_四个数字")


def fig2():
    fig, ax = page(
        "为什么先落在储能",
        "三条长板，正好对上储能的三个要求",
        source="来源：行业研究 2026-12；宁德时代与海博思创订单公告。",
        punch="大储不比能量密度，比循环和度电成本。",
        foot="说明：60GWh 为框架协议口径。")

    flow(ax, [
        ("循环够长", "1 万次以上\n20 年账算得过来", NAVY),
        ("安全够高", "300℃ 起失控\n柜子不连坐", RED),
        ("成本可预期", "钠盐自给\n不跟锂价走", TEAL),
        ("储能先落地", "聚阴离子占 77%\n三年 60GWh 订单", SLATE),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "为什么不是先上乘用车", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("能量密度", "175—180Wh/kg，跑长途要装更多电池，更重更贵。"),
        ("产业链", "硬碳、钠盐、正极都在爬坡，量小价高。"),
        ("锂价", "锂跌到 8.7 万，钠电的成本优势被压住。"),
        ("路径", "先在储能、寒区、启停、两轮车建立生态位。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.175, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_为什么先落储能")


def fig3():
    fig, ax = page(
        "三个场景，一条路径",
        "从要求最低的地方开始",
        source="来源：行业研究 2026-12；企业公开信息。",
        punch="它不去抢锂电最好的市场，去接锂电做不好的那块。",
        foot="说明：场景排序依据能量密度与成本敏感度。")

    columns(ax, [
        ("第一站", NAVY, "大储",
         "· 不追能量密度\n"
         "· 追循环次数\n"
         "· 追度电成本\n"
         "· 聚阴离子占 77%\n"
         "· 60GWh 框架订单",
         "理由", "要求正好对上\n钠电的长板\n量也最大"),
        ("第二站", RED, "寒区动力",
         "· 东北西北内蒙\n"
         "· 冬天零下 30℃\n"
         "· 铁锂要配加热\n"
         "· 加热又耗电\n"
         "· 钠电不需加热",
         "理由", "多花几百块\n换一冬天\n续航稳定"),
        ("第三站", TEAL, "启停与两轮",
         "· 对密度要求低\n"
         "· 对安全敏感\n"
         "· 对成本敏感\n"
         "· 换电场景成熟\n"
         "· 量小但稳定",
         "理由", "先跑通闭环\n再往上走\n不着急"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三个场景")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
