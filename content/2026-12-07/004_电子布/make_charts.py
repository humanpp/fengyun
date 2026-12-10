# -*- coding: utf-8 -*-
"""《一块玻璃布涨了两倍半，卡住的是 AI 服务器》配套图表

事实口径：
  · 7628 由 2025Q3 末 4.15 元/米涨至 2026-11-03 的 14.6—14.65 元/米。
  · 2116 薄布 20.2 元/米、1080 薄布 20.75—20.8 元/米。
  · 北美 PCB 订单 +56.1%、出货 +13.3%；高多层板交期 16—20 周。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "两年，涨了两倍半",
        "电子布价格（元/米）",
        source="来源：全球电子协会；产业链调研 2026-12。",
        punch="7628 从 4.15 元涨到 14.6 元。",
        foot="说明：不同厚度、不同客户的长协价差异较大。")

    hbars(ax, [
        ("1080（薄布）", 20.8, RED),
        ("2116（薄布）", 20.2, RED),
        ("7628（2026-11）", 14.6, NAVY),
        ("7628（2025Q3）", 4.15, GRAY),
    ], x_right=0.780, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="{:.2f}", label_size=8.4, value_size=9.4, scale=20.8)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "涨的是加工，不是玻璃", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("7628 厚布", "累计涨幅超 250%，12 月每米再涨 1—1.5 元。"),
        ("薄布", "年内涨超 140%，12 月每米涨 2.5—3 元。"),
        ("为什么", "不是玻璃贵，是能过认证的布不够。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.175, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图1_一块布的价格")


def fig2():
    fig, ax = page(
        "层数一多，布就不够",
        "从 12 层到 78 层",
        source="来源：全球电子协会；产业链调研 2026-12。",
        punch="订单涨 56%，出货只涨 13%，差的就是积压。",
        foot="说明：层数与线宽为 AI 服务器典型规格。")

    flow(ax, [
        ("层数翻倍", "12 层到 40—60 层\n下一代替 78 层", RED),
        ("线宽收窄", "75 微米压到\n10—15 微米", NAVY),
        ("订单积压", "订单 +56.1%\n出货 +13.3%", SLATE),
        ("交期拉长", "高多层板\n16—20 周", TEAL),
    ], y=0.610, x0=0.045, w=0.209, h=0.120, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.300, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.502, "供给为什么跟不上", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("窑炉", "一点火跑几年，扩产等于新建一座窑。"),
        ("认证", "进覆铜板厂要过介电、耐热、吸水测试，12—18 个月。"),
        ("良率", "新线爬坡一年半到两年，越薄越难。"),
        ("钱不是问题", "2026 上半年国内 PCB 扩产披露超 700 亿元。"),
    ]
    y = 0.450
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.190, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图2_为什么不够用")


def fig3():
    fig, ax = page(
        "三档产品，两条曲线",
        "覆铜板的分裂",
        source="来源：产业链调研 2026-11-26；东吴证券 2026-12-06。",
        punch="高端抢破头，低端开始卷。",
        foot="说明：涨幅与缺口为调研口径，非官方统计。")

    columns(ax, [
        ("M8 以上", RED, "缺货",
         "· 11 月底再涨 8%—10%\n"
         "· 缺口从 40% 收到 20%\n"
         "· 只有它能做 AI 板\n"
         "· 覆铜板龙头议价强\n"
         "· 交期最长",
         "结果", "价格能传下去\n客户还得等\n产能就是门槛"),
        ("M6、M7", NAVY, "走平",
         "· 价格基本不动\n"
         "· 需求不温不火\n"
         "· 用在普通服务器\n"
         "· 供给相对充足\n"
         "· 客户可挑供应商",
         "结果", "涨不动\n也跌不多\n跟着大盘走"),
        ("FR-4", GRAY, "在降价",
         "· 建滔每平米降几十元\n"
         "· 降幅 5%—8%\n"
         "· 家电消费电子用\n"
         "· 需求今年偏弱\n"
         "· 产能过剩",
         "结果", "低端在卷\n越卷越薄\n先出清"),
    ], y=0.290, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_三档产品")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
