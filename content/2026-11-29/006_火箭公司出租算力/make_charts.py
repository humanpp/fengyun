# -*- coding: utf-8 -*-
"""
《一家火箭公司，把算力租给了 AI 巨头》配套图表

事实口径（钛媒体 Edge AI Daily 2026-11-29 汇总；含《纽约时报》、SemiAnalysis 引述）：
  · 马斯克 2026-11-28：谷歌拟追加租用 SpaceX 算力；大集群租金走高、5000 卡以下降价。
  · 谷歌约每月 9.2 亿美元、约 11 万张 GPU；Anthropic 订单更大；协议至 2029 年。
  · SemiAnalysis：中小集群 Blackwell 现货价由约 15–15.5 美元/时降至 10–12 美元/时。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, hbars)


def fig1():
    fig, ax = page(
        "算力不是一个市场，是两个",
        "同一时间，两种集群的租金走势相反",
        source="来源：马斯克 2026-11-28 表述；价格数据据 SemiAnalysis 观察"
               "（经钛媒体 2026-11-29 转述）。",
        punch="说「算力过剩」和说「算力紧缺」的人，说的可能是不同的市场。",
        foot="说明：价格区间为第三方机构跟踪数据，非官方报价；实际成交价随合同条款差异很大。")

    card(ax, 0.045, 0.470, 0.400, 0.200, RED, lw=1.3)
    ax.text(0.070, 0.628, "大集群（高带宽训练）", fontsize=8.4, color=RED,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.070, 0.570, "租金上行", fontsize=22.0, color=RED,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.070, 0.505, "几万张卡连贯集群，供给有限", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.545, 0.470, 0.400, 0.200, TEAL, lw=1.3)
    ax.text(0.570, 0.628, "中小集群（5000 卡以内）", fontsize=8.4, color=TEAL,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.570, 0.570, "租金下行", fontsize=22.0, color=TEAL,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.570, 0.505, "门槛低，能提供的玩家多", fontsize=7.4, color=GRAY,
            ha="left", va="center", zorder=7)

    card(ax, 0.045, 0.300, 0.900, 0.135, LIGHT, face="white")
    ax.text(0.068, 0.400, "一个具体的价格变化", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.358, "中小集群 Blackwell 现货价：约 15–15.5 美元/时 → 10–12 美元/时，降幅约三成。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.322, "而同期，大集群的租金在往上走。",
            fontsize=7.8, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_租金在分化")


def fig2():
    fig, ax = page(
        "同一批 GPU，两条路",
        "自研的回报不确定，出租的回报确定",
        source="来源：据《纽约时报》援引知情人士转述的内部判断（经钛媒体 2026-11-29）。",
        punch="这不是放弃 AI，是把资源放在回报更确定的地方。",
        foot="说明：本图为资源分配的逻辑对比，不代表企业的正式战略说明。")

    columns(ax, [
        ("投给自研", SLATE, "回报不确定",
         "· 做出一个模型，去和头部竞争\n"
         "· 胜负不确定，投入是沉没的\n"
         "· 回报取决于能不能追上\n"
         "· 赢了回报高，输了全亏",
         "特征", "高风险、高上限，\n但周期长、变量多。"),
        ("对外出租", NAVY, "现金流确定",
         "· 每月固定收入，签到 2029 年\n"
         "· 不承担模型竞争的胜负风险\n"
         "· 客户使用带来工程经验积累\n"
         "· 但仍是「卖资源」，不是「卖产品」",
         "特征", "低风险、有天花板，\n护城河在机房与电价。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图2_两条路")


def fig3():
    fig, ax = page(
        "一个绕不开的矛盾",
        "既是供应商，又是潜在竞争者",
        source="来源：基于公开信息的机制分析。",
        punch="这门生意的天花板不只取决于机房，还取决于信任。",
        foot="说明：本图为商业结构矛盾的分析，不涉及任何具体合同条款。")

    flow(ax, [
        ("自有模型", "需要算力\n也需要数据", SLATE),
        ("出租算力", "客户是模型公司\n数据必须隔离", NAVY),
        ("利益冲突", "资源优先级\n商业信息边界", RED),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "三个必须写进合同的问题", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("数据", "客户训练数据如何隔离，谁能接触。"),
        ("优先级", "资源紧张时，合同客户与自研项目谁先。"),
        ("终止", "提前 90 天通知终止，库存与迁移怎么处理。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.4, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图3_既是供应商又是竞争者")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
