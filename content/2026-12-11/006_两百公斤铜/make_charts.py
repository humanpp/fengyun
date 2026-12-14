# -*- coding: utf-8 -*-
"""《1 兆瓦机柜用 54 伏，光铜母线就要 200 公斤》配套图表

事实口径：
  · 1MW 机柜若沿用 54V 低压直流，仅铜母线约需 200 公斤（业内估算）。
  · 800V 直流电流仅为 400V 的一半，铜损约为四分之一。
  · SST 工作频率 50Hz → 10k—100kHz；2025 年算力中心用电 1700 亿千瓦时。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, hbars, columns)


def fig1():
    fig, ax = page(
        "一块铜的重量",
        "AI 数据中心供电的四个数",
        source="来源：业内估算，经新浪财经 2026-12-02 引述；国家能源局；财联社 2026-12-01。",
        punch="这不是成本问题，是物理问题。",
        foot="说明：铜母线重量取决于供电路径与冗余设计，不同方案差异较大。")

    kpi_row(ax, [
        ("1MW 机柜铜母线", "约 200 公斤", "沿用 54V 低压直流", RED),
        ("800V 对 400V", "电流减半", "铜损约为四分之一", NAVY),
        ("SST 工作频率", "10k—100kHz", "电网为 50Hz", SLATE),
        ("算力中心用电", "1700 亿度", "2025 年，占全社会 1.6%", TEAL),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "为什么非做减法不可", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("电流", "电压低、同样功率下电流就大；电流大，导线就得粗。"),
        ("空间", "粗到一定程度，柜子里装不下，也弯不动。"),
        ("损耗", "每多一级变换，就多一次损耗；铜损按电流平方算。"),
        ("一句话", "粗到装不下的时候，方案就只剩一个。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_一块铜的重量")


def fig2():
    fig, ax = page(
        "三段并一段",
        "SST 到底替代了什么",
        source="来源：正泰电气与台达-中达电通表述，经财联社 2026-12-01 报道。",
        punch="不是把一台设备做好，是把三级变换变成一级。",
        foot="说明：为供电架构示意，实际方案在保护与冗余配置上有差异。")

    columns(ax, [
        ("原来", SLATE, "三段串联",
         "工频变压器降压\n整流\n逆变\n再插一套 UPS\n每段都有损耗与占地",
         "环节越多越吃亏", "损耗与铜\n都跟着涨"),
        ("现在", NAVY, "中压直转 800V",
         "中压交流进来\n直接出 800V 直流\n变压器与 UPS 与整流\n合并为一段\n链路变短",
         "省的是损耗\n占地与铜", "效率提几个点\n线径更细"),
        ("代价", RED, "保护要重做",
         "直流没有过零点\n电弧起来难灭\n直流断路器\n成熟产品选择有限\n各家的接口不统一",
         "最难的一段", "技术能攻关\n时间不能"),
    ], y=0.250, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图2_三段并一段")


def fig3():
    fig, ax = page(
        "机柜功率",
        "单柜功率的三个档位（千瓦）",
        source="来源：正泰电气表述，经第一财经 2026-12-01 报道。",
        punch="一个数量级的变化，把交流方案顶到了天花板。",
        foot="说明：为行业判断的功率档位，不同机房负载差异较大。")

    hbars(ax, [
        ("过去：400V 交流", 50, GRAY),
        ("现在：向 600 千瓦走", 600, NAVY),
        ("未来：1 兆瓦", 1000, RED),
    ], x_right=0.800, y_top=0.730, step=0.100, bar_h=0.056,
        value_fmt="{}", label_size=8.4, value_size=9.4, scale=1000.0)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face=PALE)
    ax.text(0.068, 0.428, "功率上去，架构就得下来", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.410, 0.410], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("几十千瓦", "400V 交流够用，铜排粗细能接受，多级变换的成本可控。"),
        ("600 千瓦", "电流与铜排截面成为瓶颈，转换损耗开始显性化。"),
        ("1 兆瓦", "交流方案触及天花板，800V 直流成为唯一出路。"),
    ]
    y = 0.380
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.170, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.038

    save(fig, "图3_机柜功率")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
