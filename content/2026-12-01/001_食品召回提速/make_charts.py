# -*- coding: utf-8 -*-
"""
《食品召回提速：二级 36 小时，三级 48 小时》配套图表

事实口径（新修订《食品召回管理办法》，2026-12-01 施行）：
  · 召回启动时限：一级 24h、二级 48h→36h、三级 72h→48h。
  · 分级：急性/亚急性中毒、严重健康损害或死亡=一级；慢性中毒、一般健康损害=二级；
    其他不符合食品安全标准=三级。
  · 网络平台知悉召回范围的食品，应采取措施停止平台销售、督促商家在显著位置刊载公告。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "三个等级，两条时限",
        "一级不动，二级三级收紧",
        source="来源：新修订《食品召回管理办法》，2026-12-01 施行。时限为「召回启动时限」。",
        punch="核心不是罚得更重，是反应更快。",
        foot="事实来源：一级 24 小时不变；二级 48→36 小时；三级 72→48 小时。")

    rows = [
        ("一级", "24 小时", "24 小时", "不变", GRAY),
        ("二级", "48 小时", "36 小时", "压缩 12 小时", RED),
        ("三级", "72 小时", "48 小时", "压缩 24 小时", RED),
    ]
    y = 0.670
    for name, before, after, note, color in rows:
        card(ax, 0.045, y - 0.098, 0.900, 0.110, color, lw=1.2)
        ax.text(0.070, y - 0.046, name, fontsize=9.0, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y - 0.046, before, fontsize=11.0, color=SLATE,
                ha="left", va="center", zorder=7)
        ax.annotate("", xy=(0.440, y - 0.046), xytext=(0.375, y - 0.046),
                    arrowprops=dict(arrowstyle="-|>", color=LIGHT, linewidth=1.4))
        ax.text(0.475, y - 0.046, after, fontsize=13.0, color=color, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.660, y - 0.046, note, fontsize=7.6, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.135

    card(ax, 0.045, 0.190, 0.900, 0.075, LIGHT, face=PALE)
    ax.text(0.068, 0.227, "一级是「吃了就出事」，等不起；二三级是「长期吃会出事」，也不能拖。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图1_时限的变化")


def fig2():
    fig, ax = page(
        "新增的一条：平台也要负责",
        "召回不能只停留在厂家的公告里",
        source="来源：新修订《食品召回管理办法》。「必要措施」的具体要求待配套细则。",
        punch="过去厂家公告了，平台上那批货还在卖。",
        foot="事实来源：平台知悉召回范围食品的，应采取措施停止平台销售、"
             "督促商家在经营主页面显著位置刊载召回公告。")

    flow(ax, [
        ("企业启动召回", "发布公告\n通知经销商", GRAY),
        ("平台知悉", "须停止销售\n不只提供场所", NAVY),
        ("督促挂公告", "商家主页\n显著位置", TEAL),
        ("消费者看到", "能查、能退\n能不再买", RED),
    ], y=0.590, x0=0.045, w=0.200, h=0.140, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.205, LIGHT, face="white")
    ax.text(0.068, 0.470, "过去的三方推诿", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.450, 0.450], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("厂家", "「我已经公告了」——公告发在自己的网站或公众号上。"),
        ("平台", "「我只是提供交易场所」——商品继续在售。"),
        ("消费者", "不知道召回信息，还在下单。"),
    ]
    y = 0.412
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.4, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_平台的新责任")


def fig3():
    fig, ax = page(
        "食品召回比汽车难在哪",
        "没有登记，就没有精准触达",
        source="来源：基于公开信息的机制分析。",
        punch="召回是最后一道闸，不是第一道。",
        foot="说明：本图为机制对比，不排除部分企业通过会员系统、订单信息进行定向通知。")

    columns(ax, [
        ("汽车召回", TEAL, "有登记，能通知到人",
         "· 车架号唯一\n"
         "· 车主信息在系统里\n"
         "· 能电话、短信、挂号信通知\n"
         "· 未召回的车辆可被识别",
         "结果", "召回率高，\n能精确到每一辆。"),
        ("食品召回", RED, "没有登记，只能广而告之",
         "· 一包饼干卖出去无记录\n"
         "· 不知道谁买了、谁吃了\n"
         "· 只能靠公告＋渠道下架\n"
         "· 已经吃掉的部分追不回",
         "结果", "速度再快，也只能\n追到还在货架上的。"),
    ], y=0.340, h=0.400, x0=0.045, gap=0.024, w=0.438)

    save(fig, "图3_为什么比汽车难")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
