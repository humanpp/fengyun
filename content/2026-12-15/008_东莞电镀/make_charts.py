# -*- coding: utf-8 -*-
"""《电镀厂开始挑单了：不是涨价，是排不上》配套图表"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, columns, vbars)


def fig1():
    fig, ax = page(
        "入园是硬约束",
        "供给弹性没了",
        source="来源：中国工业新闻网珠三角调研（2026-09-21）。",
        punch="排产周期变长，不是因为订单暴增。",
        foot="说明：广东省电镀项目执行入园管理原则，新建产线须进专业园区。")

    kpi_row(ax, [
        ("市场规模", "约 1,850 亿", "2026 年，同比 +3.2%", NAVY),
        ("淘汰整改", "超 15%", "小型电镀作坊占比", RED),
        ("表面处理净利率", "7.2%", "门槛高、供给可控", TEAL),
        ("CNC 净利率", "5.1%", "三年报价降 27%", GRAY),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么排不上", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("存量", "未入园、手续不全的小作坊持续被清退。"),
        ("增量", "新建须进园区，园区容量与排污指标有限。"),
        ("结果", "需求波动时产能无法快速响应。"),
        ("表现", "交期变长、插单变难、议价权转移。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_入园门槛")


def fig2():
    fig, ax = page(
        "一边饱和，一边紧缺",
        "低端在出清，高端在排队",
        source="来源：中国工业新闻网珠三角调研 2026。",
        punch="不是行业不行了，是行业在分层。",
        foot="说明：订单结构为调研口径，不代表全行业统计。")

    columns(ax, [
        ("冰", GRAY, "基础镀种",
         "普通镀锌、\n常规挂镀镍、\n滚镀。\n\n产能饱和，\n低价竞争激烈。\n\n单价难以上调。",
         "结果", "利润被\n持续压缩。"),
        ("火", RED, "功能性镀层",
         "模具、精密\n零部件所需。\n\n需求持续增长，\n供给受限。\n\n供给向两类\n主体集中。",
         "结果", "需要排队、\n需要评估。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.440)

    save(fig, "图2_一边饱和一边紧缺")


def fig3():
    fig, ax = page(
        "门槛就是利润",
        "同一个产业链，不同的净利率",
        source="来源：行业专项研究报告 2026；产业世界。",
        punch="稀缺的后果不是涨价，是不可控。",
        foot="说明：净利率为调研样本均值，不同企业差异较大。")

    columns(ax, [
        ("成本", NAVY, "四项固定",
         "园区污水处理费、\n药剂、\n污泥危废处置、\n环保设备运维。\n\n按月发生，\n与产量弱相关。",
         "含义", "不开机\n也要付钱。"),
        ("应对", RED, "三条路",
         "涨价 → 丢订单。\n\n降本 → 可能\n触及合规红线。\n\n退出 → 产能\n进一步收缩。",
         "结果", "三条路\n对下游都不好。"),
        ("替代", TEAL, "干法镀膜",
         "DLC/PVD：\n干法真空，\n不属电镀类别。\n\n可在厂内完成。\n\n厚层补尺寸\n仍要靠电镀。",
         "价值", "把关键工序\n从外部不确定性\n拿回来。"),
    ], y=0.210, h=0.490, x0=0.045, gap=0.030, w=0.293)

    save(fig, "图3_门槛就是利润")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done")
