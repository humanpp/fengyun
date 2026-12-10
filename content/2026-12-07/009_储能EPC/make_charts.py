# -*- coding: utf-8 -*-
"""《储能电站每瓦 1.1 元，电池系统只占一半》配套图表

事实口径：
  · 4h 储能系统设备报价 0.565 元/Wh（铁岭 100MW/400MWh）。
  · 2h EPC 均价 1.1094 元/Wh、4h EPC 均价 0.9809 元/Wh。
  · 山东阳信 1.113 元/Wh、贵州六盘水 1.1 元/Wh、东莞茶山限价 1.3 元/Wh。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "一半是电池，一半是别的",
        "储能电站各口径价格（元/瓦时）",
        source="来源：储能头条周分析；各地招标公告 2026-12。",
        punch="电池 0.565，电站 1.1，中间那 0.54 是必须花的。",
        foot="说明：系统设备、PC 与 EPC 口径不同，不可直接比较。")

    hbars(ax, [
        ("东莞茶山 EPC 限价", 1.30, GRAY),
        ("山东阳信 EPC", 1.113, RED),
        ("2 小时 EPC 均价", 1.109, RED),
        ("4 小时 EPC 均价", 0.981, SLATE),
        ("储能系统设备", 0.565, NAVY),
    ], x_right=0.780, y_top=0.770, step=0.062, bar_h=0.050,
        value_fmt="{:.3f}", label_size=8.0, value_size=9.0, scale=1.30)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "为什么 4 小时更便宜", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("按瓦算的", "PCS、升压站、土建、并网，跟功率走，不跟电量走。"),
        ("按瓦时算的", "电池容量。4 小时比 2 小时多一倍。"),
        ("结果", "分母大了，单位造价就低了，但总价更高。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_系统与EPC")


def fig2():
    fig, ax = page(
        "那 0.54 元花在哪",
        "一个储能电站的九个部件",
        source="来源：招标文件与行业调研 2026-12。",
        punch="变压器和土建，是降不下来的那一半。",
        foot="说明：成本占比为定性归纳，不同项目差异明显。")

    flow(ax, [
        ("电池系统", "电芯、模组\n0.565 元/瓦时", NAVY),
        ("PCS", "直流变交流\n国内竞争充分", SLATE),
        ("升压与土建", "主变、开关柜\n场地、道路", RED),
        ("EPC 总价", "1.1 元/瓦时\n另一半在这", TEAL),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "为什么非电池部分降不下来", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("变压器", "交货排到 2027 年，价格在涨。"),
        ("并网", "接入方案、验收、通信，排队时间长。"),
        ("土建", "土地、人工、混凝土，刚性成本。"),
        ("消防温控", "标准越来越严，投入只增不减。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_钱花在哪")


def fig3():
    fig, ax = page(
        "三方各算各的账",
        "电芯、集成、业主",
        source="来源：招标公告；行业周报 2026-12-07。",
        punch="上游涨、下游压，中间的集成商最难受。",
        foot="说明：三方立场为公开信息归纳。")

    columns(ax, [
        ("电芯厂", NAVY, "保价",
         "· 314Ah 0.340 元/Wh\n"
         "· 100Ah 0.380 元/Wh\n"
         "· 液冷系统报价持平\n"
         "· 大电芯是新筹码\n"
         "· 产能仍然偏紧",
         "心态", "我的货不愁卖\n价格不轻易让\n等新线投产"),
        ("集成商", RED, "两头挤",
         "· 上游涨价\n"
         "· 下游中标价创新低\n"
         "· 毛利十几个点\n"
         "· 两个点就吃光\n"
         "· 订单多利润薄",
         "心态", "不接没量\n接了没利\n只能拼交付"),
        ("业主", TEAL, "算不过来",
         "· 造价 1.1 元/瓦时\n"
         "· 收益不确定\n"
         "· 招标多、装机少\n"
         "· 等容量电价\n"
         "· 观望为主",
         "心态", "不是不想建\n是账算不过\n等机制落地"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三方账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
