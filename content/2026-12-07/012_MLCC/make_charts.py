# -*- coding: utf-8 -*-
"""《几毛钱的电容涨了 93%，交期拉到 40 周》配套图表

事实口径：
  · 华新科 0603 部分产品涨幅逾九成、最高 93%；0402 上调三成至五成。
  · AI 服务器用 MLCC 交期由 35 周拉长至 40 周。
  · 高容 MLCC 交期由 8—12 周延长至 26—40 周。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "通用规格也涨了",
        "MLCC 报价涨幅（%）",
        source="来源：经济日报/快科技 2026-12-07。",
        punch="涨的不是高端料，是 0603、0402 这些大路货。",
        foot="说明：为部分规格报价涨幅，不同客户差异很大。")

    hbars(ax, [
        ("0603 最高一款", 93, RED),
        ("0603 一般料", 60, RED),
        ("0402 小尺寸", 40, NAVY),
    ], x_right=0.790, y_top=0.740, step=0.100, bar_h=0.060,
        value_fmt="+{}%", label_size=8.6, value_size=10.0, scale=93)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "比涨价更麻烦的是交期", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("AI 服务器用", "交期由 35 周拉长到 40 周，约供需平衡时的 3.3 倍。"),
        ("高容产品", "交期由 8—12 周延长到 26—40 周。"),
        ("现货", "部分紧缺型号价格跳涨 10—15 倍。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.185, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_涨了多少")


def fig2():
    fig, ax = page(
        "一台机架 50 万颗",
        "AI 把产能吸走了",
        source="来源：Chosun Biz 2026-12-03；集微咨询 2026。",
        punch="芯片越强，电容越多。",
        foot="说明：单机用量为特定机型披露值。")

    flow(ax, [
        ("单机用量涨", "Rubin 50—60 万颗\n比上代多约 36%", RED),
        ("产能被占", "原厂优先接\n高阶订单", SLATE),
        ("交期拉长", "40 周\n等于供需 3.3 倍", NAVY),
        ("涨价外溢", "高端缺到\n0603 也涨", TEAL),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "为什么 AI 要用这么多电容", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("作用", "稳压。芯片功耗剧烈波动时，电压不能晃。"),
        ("趋势", "单个 GPU 所需总电容量，每年翻一倍。"),
        ("光模块", "单台 1.6T 光模块要 500—1000 颗。"),
        ("结果", "AI 越热，电容越缺，通用规格也被挤。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.150, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_为什么突然缺")


def fig3():
    fig, ax = page(
        "三种玩家，三本账",
        "谁在赚这轮缺货的钱",
        source="来源：公开报道 2026-12；集微咨询 2026。",
        punch="卖方市场里，不降价就是涨价。",
        foot="说明：财务数据为公司公开披露。")

    columns(ax, [
        ("日韩原厂", NAVY, "定价权",
         "· 三星电机均价 +21.4%\n"
         "· 被动元件利润 +84.3%\n"
         "· 村田 5 年投 1 万亿日元\n"
         "· 长约锁六成产能\n"
         "· 2027 几无新增",
         "位置", "不降价\n就是涨价\n客户还得签"),
        ("台系厂商", RED, "接外溢",
         "· 华新科 0603 涨 93%\n"
         "· 订单出货比 1.8\n"
         "· 国巨利用率超 95%\n"
         "· 扩产 10%—15%\n"
         "· 能见度约半年",
         "位置", "日韩腾出的\n中低容订单\n先落到这里"),
        ("国产厂商", TEAL, "抢窗口",
         "· 三环介质层 1 微米以下\n"
         "· 向车规、中高压延伸\n"
         "· 消费级价格跌五成\n"
         "· 承接溢出订单\n"
         "· 认证周期长",
         "位置", "窗口是真的\n门槛也是真的\n进得去才算"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三类玩家")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
