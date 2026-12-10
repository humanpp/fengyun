# -*- coding: utf-8 -*-
"""《一块电池要填 71 项数据，缺一环就不能卖欧洲》配套图表

事实口径：
  · 数字电池护照 2027-02-18 强制上线；71 项细分数据点。
  · 2026 年 1—7 月中国锂电池出口 580.01 亿美元 +41%，欧盟约占四成。
  · 最大碳足迹阈值 2027-07-01；再生材料第一轮达标 2031 年。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, columns, kpi_row, flow)


def fig1():
    fig, ax = page(
        "一块电池的门槛",
        "数字电池护照的四个数",
        source="来源：欧盟（EU）2023/1542 法规文本与附件；海关总署统计。",
        punch="没有护照，一律禁售。",
        foot="说明：70 天为 2026-12-10 至 2027-02-18 的自然日天数。")

    kpi_row(ax, [
        ("强制上线", "2027-02-18", "距今 70 天", RED),
        ("需要填报", "71 项", "细分数据点", NAVY),
        ("锂电池出口", "580 亿美元", "2026 年 1—7 月，+41%", SLATE),
        ("欧盟占比", "约四成", "2025 年为 42.1%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "这张护照考的不是一家企业", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("链条", "从矿山冶炼一直拉到回收，缺一环都不算数。"),
        ("连坐", "链上有一个环节拿不出数据，整块电池就没有护照。"),
        ("现状", "一级供应商已跑完碳核算，二三级连底账都没建。"),
        ("一句话", "等于让一百家供应商，同时交一份合格的作业。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_一块电池的门槛")


def fig2():
    fig, ax = page(
        "五类数据",
        "71 项数据点填什么",
        source="来源：欧盟（EU）2023/1542 法规文本；欧盟委员会数字电池护照指南 2026-07-28。",
        punch="每一格都要有上游文件支持，不是一张自评表。",
        foot="说明：数据点数量存在「71 项」与「近百项」两种口径。")

    columns(ax, [
        ("溯源类", RED, "从矿山到电芯",
         "锂钴镍来自哪个矿\n冶炼在哪、能耗多少\n电芯用什么工艺\n电池包在哪组装\n每一项要穿透到凭证",
         "最难在矿端", "矿端数据\n分散在多方"),
        ("碳足迹类", NAVY, "每千瓦时排多少",
         "按每千瓦时计\n全生命周期口径\n煤电与水电差几倍\n绿电因子要互认\n否则天然低一档",
         "最难在电网", "能源结构\n企业改不了"),
        ("材料与回收", TEAL, "十年后的账",
         "再生材料占比\n拆解说明与工艺\n回收效率指标\n2031 年钴 16%\n2036 年钴 26%",
         "最难在时间", "现在就要\n布回收渠道"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_五类数据")


def fig3():
    fig, ax = page(
        "连坐链条",
        "一个环节断，整块电池就废",
        source="来源：欧盟（EU）2023/1542 法规文本；顶端新闻 2026-12。",
        punch="车造得再好，也过不了关。",
        foot="说明：为法规的审计逻辑示意，实际核查由第三方机构执行。")

    flow(ax, [
        ("矿山与冶炼", "能耗凭证\n运输记录", RED),
        ("正负极材料", "工序能耗\n排放因子", NAVY),
        ("电芯与模组", "工艺与\n绿电比例", SLATE),
        ("电池包与整车", "汇总 71 项\n备案注册", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.290, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.492, "时间表是分步收紧的", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.474, 0.474], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("2027 年 2 月｜有没有", "护照强制上线，绑定二维码，没护照禁售。"),
        ("2027 年 7 月｜够不够", "最大碳足迹阈值生效，超标直接失去入场资格。"),
        ("2031 与 2036 年｜用多少", "再生材料比例两轮达标，钴从 16% 到 26%。"),
        ("一句话", "2 月只是有没有，7 月才是够不够。"),
    ]
    y = 0.442
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.238, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_连坐链条")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
