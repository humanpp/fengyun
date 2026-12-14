# -*- coding: utf-8 -*-
"""《瓦楞纸涨 50 块，纸箱厂还是不敢接单》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, hbars)


def fig1():
    fig, ax = page(
        "涨 50，跌几百",
        "这不是涨价，是止跌",
        source="来源：生意社 2026-12-10；中国纸网 2026-12-01、12-09。",
        punch="函件可以发，成交要靠谈。",
        foot="说明：价格为出厂参考均价与区域口径，克重与地区差异较大。")

    kpi_row(ax, [
        ("12-10 瓦楞均价", "2,738 元", "周涨 1.71%", NAVY),
        ("11 月瓦楞均价", "3,320 元", "同比 +15.3%", SLATE),
        ("局部低点", "2,900 元", "已逼近盈亏平衡", RED),
        ("12 月涨价函", "+50 元", "多家纸厂同步", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么是“止跌式涨价”", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("跌幅", "跌的时候是几百块一吨，涨的时候是 50 块。"),
        ("意图", "稳住市场信心，阻止价格继续下滑。"),
        ("风险", "龙头涨价函若没有跟涨与成交验证，容易“函件失效”。"),
        ("关键", "12 月中旬停机函能不能真正落地。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_涨50跌几百")


def fig2():
    fig, ax = page(
        "成本推动，不是需求拉动",
        "废纸一周涨 9.3%",
        source="来源：生意社 2026-12-10（浙江废黄板纸 A 级 1,622 元/吨）。",
        punch="需求其实没有消失，它只是“不着急买”。",
        foot="说明：废纸价格为到厂收购参考价，地区差异明显。")

    hbars(ax, [
        ("瓦楞原纸 140g（元/吨）", 2738, NAVY),
        ("箱板纸 11 月均价（元/吨）", 3765, TEAL),
        ("瓦楞纸 11 月均价（元/吨）", 3320, SLATE),
        ("废黄板纸 A 级（元/吨）", 1622, RED),
    ], x_right=0.780, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{}", label_size=8.2, value_size=9.2, scale=4200.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.418, "天气一扰，废纸就到不了货", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "北方降雪、南方降雨，打包站出货放缓，纸厂提价吸货。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.330, "下游随用随采、谨慎囤货，大单偏少——没人愿意囤纸。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_成本与需求")


def fig3():
    fig, ax = page(
        "过剩的结构",
        "一边发涨价函，一边停机",
        source="来源：中国纸网、生意社 2026。",
        punch="停机不是减产，是控量保价。",
        foot="说明：产能与停机数据为行业公开口径，非全样本统计。")

    columns(ax, [
        ("头部", TEAL, "一体化",
         "有自备电厂、\n有浆纸一体化。\n\n成本更低，\n能扛价格战。\n\n涨价函主要由\n它们发起。",
         "优势", "成本低一档，\n活得更久。"),
        ("中部", NAVY, "停机调节",
         "靠年度检修、\n阶段性减产\n收缩供给。\n\n库存去化，\n再发涨价函。",
         "风险", "只要有一家\n偷偷多开，\n价格立刻崩。"),
        ("小厂", RED, "价格最低时开工",
         "没有议价权，\n只能随行就市。\n\n订单一断，\n立刻停摆。",
         "结果", "出清最快，\n也最无声。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_过剩的结构")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
