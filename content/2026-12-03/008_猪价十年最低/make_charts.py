# -*- coding: utf-8 -*-
"""《猪价跌到十年最低，为什么反弹这么弱》配套图表

事实口径（中国养猪网 2026-12-02 监测；华泰期货 2026-12-02 研报）：
  · 12-02 外三元均价 9.88 元/公斤，同比 -13.86%、环比 +7.16%。
  · 11 月标猪一度跌至 8.52 元/公斤（十年新低），立冬后涨至 9.95（+16.78%）。
  · 玉米 2311 元/吨、豆粕 3051 元/吨；猪粮比 4.28:1。
  · 屠宰开工率 36%—38%，同比低 1 个百分点；出栏均重 125.69 公斤。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row)


def fig1():
    fig, ax = page(
        "十年最低，反弹 17%，还是比去年低一成",
        "生猪价格的两个方向",
        source="来源：中国养猪网 2026-12-02 监测。为全国均价，各省差异显著。",
        punch="这不是反转，是超跌之后的喘息。",
        foot="事实来源：12-02 外三元 9.88 元/公斤（同比 -13.86%）；11 月低点 8.52 元（十年新低）；"
             "立冬后涨至 9.95 元（+16.78%）。")

    kpi_row(ax, [
        ("11 月低点", "8.52 元", "公斤（十年新低）", RED),
        ("阶段高点", "9.95 元", "涨近 16.78%", TEAL),
        ("12-02 均价", "9.88 元", "同比仍 -13.86%", NAVY),
    ], x0=0.045, y=0.575, w_each=0.283, h=0.145, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.190, LIGHT, face="white")
    ax.text(0.068, 0.462, "猪粮比 4.28:1，是什么水平", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.442, 0.442], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.402, "生猪价 ÷ 玉米价。行业通行认为 6:1 左右是盈亏平衡点。",
            fontsize=7.7, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.362, "4.28:1 意味着：猪价在十年低位，成本没降，养殖端明显亏损。",
            fontsize=7.7, color=RED, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.322, "玉米 2311 元/吨（同比 -0.26%）、豆粕 3051 元/吨（同比 -0.29%），饲料没大涨。",
            fontsize=7.4, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图1_十年新低")


def fig2():
    fig, ax = page(
        "为什么反弹这么弱",
        "涨价的推手是「控量」，不是「产能少了」",
        source="来源：华泰期货 2026-12-02 研报；中国养猪网监测。",
        punch="控量是主动行为，价格一到心理价位，出栏还会放出来。",
        foot="说明：本图为原因的定性分析，不含价格预测。")

    flow(ax, [
        ("供给多", "能繁母猪 4038 万头\n出栏均重 125.69 公斤", SLATE),
        ("需求弱", "屠宰开工率 36%—38%\n同比低 1 个百分点", NAVY),
        ("天气扰乱", "冬偏暖\n南方腌腊启动晚", TEAL),
        ("短期控量", "12 月出栏日均\n环比 -7.55%", RED),
    ], y=0.590, x0=0.045, w=0.209, h=0.145, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "压在心头的两块石头", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.412, "一是冻品库存未清，二是出栏均重偏高。这两条还在，供给压力就一直在。",
            fontsize=7.7, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "还有一个时间窗口：11 月二育补栏的 130 公斤以上大猪，出栏窗口正落在 12 月中下旬，",
            fontsize=7.5, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.334, "与规模场年度冲量叠加，届时供给释放会明显加速。",
            fontsize=7.7, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图2_为什么反弹弱")


def fig3():
    fig, ax = page(
        "三个矛盾",
        "养殖业的老问题，这一轮又出现了",
        source="来源：基于产业规律的分析。",
        punch="越亏越养，越养越亏，直到现金流断裂。",
        foot="说明：本图为机制分析，不含企业经营数据。")

    rows = [
        ("去化一年，价格还低", "母猪减少要到十个月后才体现为出栏减少，且去化幅度不足以抵消此前扩张。", SLATE),
        ("亏钱却不退出", "猪舍设备是沉没成本，退出等于全打水漂；继续养至少摊薄固定成本。", NAVY),
        ("调控能改节奏难改总量", "收储可短期托价，但产能过剩时价格终究回归供需。", TEAL),
    ]
    y = 0.690
    for name, note, color in rows:
        card(ax, 0.045, y - 0.115, 0.900, 0.128, color, lw=1.2)
        ax.text(0.070, y - 0.048, name, fontsize=8.0, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.300, y - 0.048, note, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.130

    card(ax, 0.045, 0.220, 0.900, 0.080, LIGHT, face=PALE)
    ax.text(0.068, 0.278, "12 月 1 日全国批发市场猪肉均价 15.71 元/公斤（比前一天 +2.3%），对消费者仍是实惠价。",
            fontsize=7.4, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.242, "但养殖端长期亏损会导致产能退出，明年下半年供给可能收紧。",
            fontsize=7.6, color=DARK, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图3_三个矛盾")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
