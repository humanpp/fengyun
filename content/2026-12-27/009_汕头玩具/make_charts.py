# -*- coding: utf-8 -*-
"""《汕头玩具卖出去还能收算力费：一天出海上千亿词元》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars, flow)


def fig1():
    fig, ax = page(
        "四个数",
        "汕头「词元出海」：时延、规模与订单",
        source="来源：羊城晚报（2026-12-22）、汕头市人民政府（2026-12-26）。",
        punch="卖一只玩具，赚的是「长期算力服务费」。",
        foot="说明：为报道口径，统计方法与样本未披露。")

    kpi_row(ax, [
        ("一次交互", "900 毫秒", "语音到汕头、再回传玩具", RED),
        ("每天出海词元", "上千亿", "汕头每天出海调用量", NAVY),
        ("海外每天需求", "3 万亿+", "海外对汕头的词元需求", SLATE),
        ("澄海玩博会", "3,300 万美元", "3 场跨国对接会意向成交", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "「词元出海」是什么", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("模式", "数据留在境内、服务卖到境外：海外用户按调用量付费"),
        ("链路", "语音经海底光缆到汕头算力专区，大模型推理后回传玩具"),
        ("生意", "玩具企业从「卖一件赚一件」，变成「卖硬件 + 长期算力服务费」"),
        ("场景", "AI 玩具、AI 短剧、跨境电商；汕头布局词元经济、国际零碳算力港"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.132, y, text, fontsize=7.0, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数")


def fig2():
    fig, ax = page(
        "词元怎么走",
        "一次海外对话的跨境链路（约 900 毫秒）",
        source="来源：羊城晚报（2026-12-22）。",
        punch="数据留境内，服务卖境外。",
        foot="说明：为报道描述的单次交互示意，实际时延受网络与负载影响。")

    flow(ax, [
        ("玩具说话", "语音采集", NAVY),
        ("海底光缆", "传到汕头", SLATE),
        ("算力专区", "大模型推理", RED),
        ("回答回传", "约 900 毫秒", TEAL),
    ], y=0.420, x0=0.045, w=0.200, h=0.110, gap=0.040)

    card(ax, 0.045, 0.220, 0.900, 0.120, LIGHT, face=PALE)
    ax.text(0.068, 0.300, "海外用户说一句话 → 汕头算力专区完成推理 → 回答传回玩具：一次交互约 900 毫秒",
            fontsize=8.0, color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.text(0.068, 0.255, "汕头每天出海的词元已上千亿，海外每天对汕头的词元需求超过 3 万亿。",
            fontsize=7.2, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图2_词元怎么走")


def fig3():
    fig, ax = page(
        "三层账",
        "玩具厂、平台、市场：谁赚哪一段",
        source="来源：羊城晚报（2026-12-22）、汕头市人民政府（2026-12-26）。",
        punch="硬件是入口，服务是长期收入。",
        foot="说明：为产业链分工梳理，不指向具体买卖判断。")

    columns(ax, [
        ("玩具厂", NAVY, "硬件 + 服务",
         "从「卖一件赚\n一件」变成\n「卖硬件 + 长期\n赚算力服务费」；\n硬件是入口；\n服务是持续收入；\n竞争要素从\n模具、交期，\n转向「聪明」\n与稳定性。",
         "卖硬件+服务", "长期收入"),
        ("平台", RED, "按调用量",
         "国产大模型做成\n平台，海外用户\n按调用量付费；\n数据留在境内、\n服务卖到境外；\n一次交互约\n900 毫秒；\n汕头布局词元\n经济与国际\n零碳算力港。",
         "按量收费", "合规是前提"),
        ("市场", TEAL, "3,300 万美元",
         "澄海玩博会：\n55 个国家和地区\n采购商到会，3 场\n对接会意向成交\n约 3,300 万美元；\nAI 玩具、AI 短剧、\n跨境电商乘势\n而上；广货行\n天下冬季行动\n落地华强北。",
         "3300万美元", "订单在海外"),
    ], y=0.210, h=0.470, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_三层账")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
