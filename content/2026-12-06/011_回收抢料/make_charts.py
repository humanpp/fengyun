# -*- coding: utf-8 -*-
"""《回收产能是退役电池的四倍，正规厂却抢不到货》配套图表

事实口径：
  · 名义产能 423.3 万吨/年（白名单 156 家）；2024 年实际回收约 65.4 万吨。
  · 2025 年退役量近 50 万吨；产能利用率 15.5%—20%。
  · 约七成流向非正规渠道，小作坊报价高 20%—30%。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "四倍产能，五分之一开工",
        "动力电池回收：产能与来料（万吨）",
        source="来源：绿色和平 2025-12 报告；中国物资再生协会 2026。",
        punch="缺的不是产能，是能收得到的废电池。",
        foot="说明：名义产能含已备案未投产产线。")

    hbars(ax, [
        ("名义产能", 423.3, GRAY),
        ("2024 实际回收", 65.4, NAVY),
        ("2025 年退役量", 50.0, RED),
    ], x_right=0.790, y_top=0.740, step=0.100, bar_h=0.060,
        value_fmt="{:.1f} 万吨", label_size=8.6, value_size=10.0, scale=423.3)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "三个比例，说明问题在哪", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("产能利用率", "15.5% 到 20%，四百多万吨产能闲着。"),
        ("非正规渠道", "约七成退役电池流向小作坊。"),
        ("规范化回收率", "不足 25%，好料收不到、难料没人要。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_四倍产能")


def fig2():
    fig, ax = page(
        "电池从哪条路走的",
        "七成绕开了正规渠道",
        source="来源：《光明日报》2026-10-27；六部门暂行办法；工信部第 20 号公告。",
        punch="不是价格竞争，是成本外部化。",
        foot="说明：比例来自多家机构调研，口径略有差异。")

    flow(ax, [
        ("报废车辆", "车电一体报废\n缺电池按缺失认定", GRAY),
        ("渠道分流", "七成流向\n非正规渠道", RED),
        ("拆解打粉", "黑粉、铜铝\n电解液处理", NAVY),
        ("湿法提炼", "锂 96.5%\n镍钴锰 99.6%", TEAL),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "2026 年改的三条", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("车电一体", "车不带电池不给注销，电池有数字身份证。"),
        ("白名单收缩", "梯次白名单废止 100 家移出，再生由 148 家收到 63 家。"),
        ("处罚联动", "受罚企业两年内不得申报规范条件。"),
        ("效果", "非规范渠道占比由约 72% 降到 35% 以下。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_废电池去哪了")


def fig3():
    fig, ax = page(
        "同一堆废电池，三种做法",
        "正规军与作坊的成本差在哪",
        source="来源：企业公开披露；《中国能源报》2026-03-25。",
        punch="三元是生意，铁锂是责任。",
        foot="说明：毛利为公开口径的行业区间。")

    columns(ax, [
        ("邦普循环", NAVY, "规模最大",
         "· 回收 21.0 万吨\n"
         "· 市占率 30.5%\n"
         "· 营收 389 亿元\n"
         "· 锂回收率 96.5%\n"
         "· 镍钴锰 99.6%",
         "关键", "三元湿法\n毛利约 10%\n铁锂不足 4%"),
        ("格林美", TEAL, "拆解见长",
         "· 拆解 52,576 吨\n"
         "· 营收 371.24 亿元\n"
         "· 锂回收率超 96.5%\n"
         "· 六个回收中心\n"
         "· 合规网络铺全国",
         "关键", "靠规模摊成本\n靠合规拿货源\n靠材料再造赚钱"),
        ("小作坊", RED, "成本最低",
         "· 不建污水处理\n"
         "· 不开票不交税\n"
         "· 只收三元好料\n"
         "· 报价高 20—30%\n"
         "· 废液就地处理",
         "关键", "成本外部化\n所以出得起价\n所以管不住"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三种做法")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
