# -*- coding: utf-8 -*-
"""《电池十五年来第二次涨价，储能涨23%车用涨2%》配套图表

事实口径（BNEF 2026-12-01《2026 年电池价格调研》）：
  · 全球电池组容量加权均价 117 美元/千瓦时，同比 +5%。
  · 固定式储能 +23% 至 89；电动车电池组 +2%。
  · 北美 +16% 至 145；欧洲 -4% 至 130；印度 +3% 至 121。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "同一个 5%，里面是分裂的",
        "2026 年电池组价格同比变化（%）",
        source="来源：彭博新能源财经《2026 年电池价格调研》，2026-12-01。",
        punch="固定储能涨 23%，装车电池只涨 2%。",
        foot="说明：容量加权口径，不同机构绝对值不可直接比较。")

    hbars(ax, [
        ("固定式储能", 23, RED),
        ("北美市场", 16, SLATE),
        ("全球平均", 5, NAVY),
        ("印度市场", 3, GRAY),
        ("电动车电池", 2, TEAL),
        ("欧洲市场", -4, GRAY),
    ], x_right=0.800, y_top=0.780, step=0.070, bar_h=0.048,
        value_fmt="{:+.0f}%", label_size=8.4, value_size=9.2, scale=23)

    kpi_row(ax, [
        ("全球均价", "117", "美元/千瓦时", NAVY),
        ("固定储能", "89", "美元/千瓦时", RED),
        ("储能涨幅", "+23%", "各领域第一", RED),
        ("车用涨幅", "+2%", "同一批产能", TEAL),
    ], x0=0.058, y=0.180, w_each=0.205, h=0.150, gap=0.020)

    save(fig, "图1_三个涨幅")


def fig2():
    fig, ax = page(
        "涨的不是锂，是产线",
        "名义产能过剩，有效供给紧缺",
        source="来源：OFweek 锂电网 2026-12；同花顺财经 2026-12-05。",
        punch="过剩的是名义产能，紧缺的是合格产能。",
        foot="说明：产能数据为行业统计口径，含在建与规划项目。")

    flow(ax, [
        ("名义产能", "2000GWh 以上\n是需求两倍", SLATE),
        ("有效供给", "认证与交付\n卡住中小厂", RED),
        ("规格换挡", "314 收紧\n500Ah 未放量", NAVY),
        ("价格上行", "314 涨 18%\n587 挂 0.415", TEAL),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "三个数字看紧张程度", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("314Ah", "0.31 涨到 0.365 元/瓦时，涨幅 18%。"),
        ("587Ah", "挂牌 0.415 元起，一直没跟着锂价动。"),
        ("新产线", "500Ah 以上建设 12—18 个月，尚未放量。"),
        ("排产表", "头部订单已排到 2027 年二季度。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.160, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_产能去哪了")


def fig3():
    fig, ax = page(
        "三层推手，一起往上顶",
        "成本上行的三个来源",
        source="来源：财政部等三部门 2026 年第 20 号公告；同花顺财经 2026-12-05。",
        punch="涨价不是因为锂贵了，是因为能交货的产线不够。",
        foot="说明：税费折算基于 1GWh、0.4 元/瓦时假设。")

    columns(ax, [
        ("第一层", RED, "产线换挡",
         "· 314 产线扩建有限\n"
         "· 500Ah 新线在建\n"
         "· 爬坡期 12—18 个月\n"
         "· 老线转产要停机\n"
         "· 有效供给断档",
         "结果", "订单排到\n2027 年二季度\n有钱买不到货"),
        ("第二层", NAVY, "政策成本",
         "· 消费税 2% 起征\n"
         "· 2027 年 9 月到 4%\n"
         "· 出口退税 9% 降到 6%\n"
         "· 2027 年 1 月取消\n"
         "· 每瓦时多 2—4 分",
         "结果", "出口报价\n要重新谈\n低毛利先出局"),
        ("第三层", TEAL, "能力升级",
         "· 4 小时系统占比升\n"
         "· 要顶峰能力\n"
         "· 要构网支撑\n"
         "· 要黑启动\n"
         "· 同瓦时卖更多能力",
         "结果", "按元/瓦时看涨\n按元/千瓦看\n涨得更快"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三个推手")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
