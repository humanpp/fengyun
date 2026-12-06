# -*- coding: utf-8 -*-
"""《锂价一周跌 7.8%，储能电芯只跌了 0.42%》配套图表

事实口径（SMM 经中国证券报 2026-12-04；BNEF 2026-12-01；中关村储能联盟）：
  · 11-27 碳酸锂 8.435 万元/吨、周降 7.8%；314Ah 储能电芯 0.354 元/Wh、周降 0.42%。
  · 5MWh 直流侧预制舱均价持平。
  · BNEF：全球电池组 117 美元/kWh、+5%；固定式储能 89 美元/kWh、+23%。
  · 10 月新增投运新型储能平均时长 3.30 小时、同比 +0.93 小时。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "一周之内，两个跌幅",
        "截至 2026 年 11 月 27 日的周环比变化",
        source="来源：上海有色网（SMM），经中国证券报 2026-12-04 报道。",
        punch="原料跌得很快，产品跌得很慢，中间是库存周期。",
        foot="说明：两者计价单位不同（元/吨 vs 元/瓦时），不可直接换算。")

    kpi_row(ax, [
        ("电池级碳酸锂", "8.435万", "元/吨，周降 7.8%", NAVY),
        ("314Ah 储能电芯", "0.354", "元/Wh，周降 0.42%", RED),
        ("5MWh 预制舱", "持平", "均价一分没动", SLATE),
    ], x0=0.045, y=0.590, w_each=0.270, h=0.150, gap=0.030)

    card(ax, 0.045, 0.320, 0.900, 0.195, LIGHT, face="white")
    ax.text(0.068, 0.482, "跌 7.8% 与跌 0.42%，差了 18 倍",
            fontsize=8.6, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.464, 0.464], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.424, "不是传导慢，是传不过去——电芯厂手里握着的锂，是高价买的。",
            fontsize=8.0, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "到了预制舱这一层，跌幅直接归零。",
            fontsize=7.9, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_两个跌幅")


def fig2():
    fig, ax = page(
        "价格黏住的三个原因",
        "库存、供需、报价周期",
        source="来源：SMM 经中国证券报 2026-12-04；BNEF《2026 年电池价格调研》2026-12-01。",
        punch="在卖方市场里，成本上涨是涨价理由；成本下降，不是降价理由。",
        foot="说明：三条为机制分析，非企业官方说明。")

    columns(ax, [
        ("第一", NAVY, "高价库存还没用完",
         "· 锂到电芯有几个月\n"
         "· 现用锂按旧价买\n"
         "· 降价要等库存消化",
         "性质", "会计问题\n不是态度问题"),
        ("第二", RED, "供需偏紧",
         "· 全球电池组 +5%\n"
         "· 固定式储能 +23%\n"
         "· 中国需求旺盛\n"
         "· 部分 LFP 电芯趋紧",
         "性质", "卖方市场\n成本逻辑反过来"),
        ("第三", TEAL, "报价周期不同步",
         "· 锂是每日现货\n"
         "· 电芯按季/半年长协\n"
         "· 时滞形成成本红利",
         "性质", "红利归谁\n看谁更强势"),
    ], y=0.350, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_三个原因")


def fig3():
    fig, ax = page(
        "同样的功率，配的电池更多了",
        "平均储能时长从 2.37 小时推到 3.30 小时",
        source="来源：中关村储能产业技术联盟；2.37 小时为 3.30 − 0.93 推算值。",
        punch="不是电站变多了，是每个电站配的电池变多了。",
        foot="说明：时长增加带动电池容量需求上升，为算术推算，非机构预测。")

    flow(ax, [
        ("2025 年 10 月", "平均 2.37 小时\n（推算）", SLATE),
        ("2026 年 10 月", "平均 3.30 小时\n同比 +0.93", NAVY),
        ("同样功率", "电池容量\n多配约 39%", RED),
        ("需求被放大", "价格更难降\n账更难算", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "时长为什么在变长", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("电网要什么", "要的是「能顶住的电」，不是「能发一下的电」。"),
        ("光伏的缺口", "晚高峰出力骤降，配 2 小时顶不住，就得配 3 小时。"),
        ("补偿怎么给", "山东方案按可靠容量给钱，配得越久、越可靠，拿得越多。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.186, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_配多少")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
