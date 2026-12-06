# -*- coding: utf-8 -*-
"""《存储占成本 54%，一千块的手机先撑不住》配套图表

事实口径（IDC 2026Q3；集邦咨询 2026-12）：
  · 全球智能手机出货 2.58 亿台，同比 -21.2%。
  · 三星 -5.8%、苹果 -3.9%、小米 -29.2%、vivo -31.2%、OPPO -36%。
  · 存储占物料成本：旗舰 42%—50%，预算机 54%，PC 约 35%，投影 12% 以上。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "谁在掉量",
        "2026 年第三季度智能手机出货同比（%）",
        source="来源：IDC 数据，经 21ic 电子网/新浪财经 2026-12-01 报道。",
        punch="三个中国品牌，跌幅是全球平均的一倍半。",
        foot="说明：同比口径，不同机构统计略有差异。")

    hbars(ax, [
        ("OPPO", -36, RED),
        ("vivo", -31.2, RED),
        ("小米", -29.2, RED),
        ("全球合计", -21.2, SLATE),
        ("三星", -5.8, NAVY),
        ("苹果", -3.9, TEAL),
    ], x_right=0.800, y_top=0.780, step=0.070, bar_h=0.048,
        value_fmt="{:+.1f}%", label_size=8.4, value_size=9.2, scale=36)

    kpi_row(ax, [
        ("本季出货", "2.58", "亿台", RED),
        ("去年同期", "3.27", "亿台", SLATE),
        ("少卖", "7000", "万台", NAVY),
        ("存储涨幅", "400%", "同比", RED),
    ], x0=0.058, y=0.180, w_each=0.205, h=0.150, gap=0.020)

    save(fig, "图1_谁在掉量")


def fig2():
    fig, ax = page(
        "越便宜，越受伤",
        "存储在不同设备物料成本中的占比",
        source="来源：IDC 2026-12；虎嗅/定焦 One 2026-12。",
        punch="预算机的一半成本，是一块存储。",
        foot="说明：不同机构口径不同，占比为区间取整。")

    columns(ax, [
        ("旗舰手机", RED, "42%—50%",
         "· 原来只占 13%\n"
         "· 已超过处理器\n"
         "· 成最贵单一零件\n"
         "· 还能靠溢价挤\n"
         "· 跌幅仅个位数",
         "结果", "涨价减配\n两条路\n还撑得住"),
        ("预算手机", NAVY, "54%",
         "· 原来约 20%\n"
         "· 其他件已压到低\n"
         "· 存储按市价走\n"
         "· 涨 1300 元\n"
         "· 等于涨 65%",
         "结果", "跌 29% 到 36%\n门店先关\n品牌先掉量"),
        ("笔记本", TEAL, "约35%",
         "· 存储成本抬升\n"
         "· 整机涨价\n"
         "· 换机周期拉长\n"
         "· 三季度出货 -20.1%\n"
         "· 渠道锁价备货",
         "结果", "和手机\n同步下滑\n同一颗芯片"),
        ("投影仪", SLATE, "12%以上",
         "· 内存成本增 180 元\n"
         "· 占整机一成多\n"
         "· 三季度销量 -26.2%\n"
         "· 单价低更敏感\n"
         "· 同样减配",
         "结果", "占比不高\n但绝对额\n顶到毛利"),
    ], y=0.265, h=0.400, x0=0.045, gap=0.025, w=0.209)

    save(fig, "图2_谁最受伤")


def fig3():
    fig, ax = page(
        "循环是怎么转起来的",
        "AI 抢产能，消费电子买单",
        source="来源：IDC 2026-12；集邦咨询 2026-12；虎嗅 2026-12。",
        punch="存储从 13% 变成 40%，回不去了。",
        foot="说明：HBM 利润倍数与产能比例为行业公开口径。")

    flow(ax, [
        ("HBM 抢产能", "七到八成新增\n产能挪走", RED),
        ("消费级缺货", "手机内存\n合约价连涨", NAVY),
        ("涨价与减配", "旗舰缩到\n12—16GB", SLATE),
        ("销量下滑", "一季少卖\n7000 万台", TEAL),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "四个关键数字", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("4—6 倍", "HBM 的利润，是手机内存的倍数。"),
        ("+15%—20%", "四季度 DRAM 合约价预计涨幅。"),
        ("1500 元", "12+512GB 存储物料成本上涨额。"),
        ("+20.4%", "长鑫存储三季度 DRAM 营收环比。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=8.0, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.215, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_循环怎么转")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
