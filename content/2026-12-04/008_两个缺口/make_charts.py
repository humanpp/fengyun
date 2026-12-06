# -*- coding: utf-8 -*-
"""《1270 万毕业生，和 2200 万技工缺口》配套图表

事实口径（教育部；人社部测算；新华社 2026-12-01；中国青年报 2026-12-02）：
  · 2026 届毕业生 1270 万、+48 万，连续第八年破千万。
  · 制造业十大重点领域缺口近 3000 万，高级技工缺口超 2200 万，求人倍率 3.2。
  · 高级技工占产业工人不足 5%，德国约 25%；新能源汽车维修缺口 82.4 万。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "两张对不上的清单",
        "一边是 1270 万毕业生，一边是 2200 万技工缺口",
        source="来源：教育部公开数据；人社部测算，经中国青年报 2026-12 报道。",
        punch="这不是矛盾，是两张清单对不上。",
        foot="说明：缺口为测算值，非实时岗位空缺统计。")

    kpi_row(ax, [
        ("2026 届毕业生", "1270万", "同比 +48 万", NAVY),
        ("高级技工缺口", "2200万", "制造业总缺口近 3000 万", RED),
        ("高级技工求人倍率", "3.2", "一人对 3.2 个岗位", TEAL),
    ], x0=0.045, y=0.590, w_each=0.270, h=0.150, gap=0.030)

    card(ax, 0.045, 0.320, 0.900, 0.195, LIGHT, face="white")
    ax.text(0.068, 0.482, "同样是蓝领，冷热完全相反", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.464, 0.464], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.424, "流水线普工、基础文员竞争激烈；能独立判断、持证上岗、有现场经验的",
            fontsize=7.9, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "技术工人，才是真正稀缺的那一类。",
            fontsize=7.9, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_两张清单")


def fig2():
    fig, ax = page(
        "培养一个技工，要多久",
        "为什么速成班补不上缺口",
        source="来源：职业教育学制与行业通行口径，经中国青年报 2026-12-02 报道。",
        punch="手艺靠时间和重复次数堆出来，不靠课时堆出来。",
        foot="说明：周期为行业一般估计，不同工种差异较大。")

    flow(ax, [
        ("进职校", "完整培养周期\n约三年", SLATE),
        ("上产线", "会操作\n但还不能独立判断", NAVY),
        ("师傅带", "现场经验\n靠次数积累", TEAL),
        ("能独当一面", "从学徒到独立\n处置 5—8 年", RED),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "为什么企业不愿意自己培养", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("成本", "师傅带徒弟，师傅产能下降；培训占工时，试错要报废料。"),
        ("风险", "工人一旦成熟，很容易被同行小幅加薪挖走。"),
        ("结果", "收益归个人和下一任雇主，成本归上一任雇主——都等着挖人。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.146, y, text, fontsize=7.1, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_培养周期")


def fig3():
    fig, ax = page(
        "三件要看清楚的事",
        "给家里有孩子的人",
        source="来源：教育部、人社部公开数据；招聘会现场报道 2026-12-02。",
        punch="不是岗位消失了，是岗位的门槛换了。",
        foot="说明：本文不构成对任何专业或职业路径的推荐。")

    columns(ax, [
        ("第一件", NAVY, "不是二选一",
         "· 1270 万里多数进服务业\n"
         "· 或制造业技术管理岗\n"
         "· 关键在专业与技能的接口",
         "看什么", "学的和要的\n对不对得上"),
        ("第二件", RED, "看可替代性",
         "· 不在「体面」\n"
         "· 在「能不能被替代」\n"
         "· 重复流程最易被替",
         "怎么问", "这活儿\n别人多久能学会"),
        ("第三件", TEAL, "证书是门槛",
         "· 证书解决进门\n"
         "· 实操解决留下\n"
         "· 顺序不能颠倒",
         "记一句", "识图与规范\n是共同要求"),
    ], y=0.355, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三件要看清")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
