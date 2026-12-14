# -*- coding: utf-8 -*-
"""《车规芯片涨到四倍价，车企为什么就是不换供应商》配套图表

事实口径：
  · 车规 eMMC 由 25 美元涨到 110 美元；DDR4 8GB 单料号 2025 年涨近 337%。
  · 汽车占全球 DRAM 约 3%；三大原厂 70%—80% 先进制程给 HBM 与服务器 DDR5。
  · AEC-Q100 认证 2—3 年，供货周期 5—10 年；车规失效率 <1 ppm，消费级 200—300 ppm。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, kpi_row, flow, columns)


def fig1():
    fig, ax = page(
        "四个数字，一条链",
        "2026 年车规存储的四个关键数",
        source="来源：TrendForce 口径转引自三个皮匠报告 2026-09；央视财经。",
        punch="涨价只是结果，起点是汽车在产能分配表上排在最后。",
        foot="说明：不同机构口径（现货/合约/长协、是否含税）差异较大，方向一致，绝对值不可直接相加。")

    kpi_row(ax, [
        ("车规 eMMC", "25→110", "美元 / 颗，涨四倍多", RED),
        ("DDR4 单料号", "337%", "2025 年全年涨幅", NAVY),
        ("汽车占全球 DRAM", "约 3%", "产能分配排在末端", TEAL),
        ("先进制程给 AI", "70—80%", "HBM 与服务器 DDR5", SLATE),
    ], x0=0.050, y=0.600, w_each=0.216, h=0.150, gap=0.024)

    card(ax, 0.045, 0.300, 0.900, 0.250, LIGHT, face="white")
    ax.text(0.068, 0.512, "一台 10 万元的车，存储这一项多出 800 元", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.494, 0.494], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("涨价前", "全车 RAM 28GB、存储 256GB，整车存储物料成本不到 1,200 元。"),
        ("涨价后", "同一台车，这一项成本接近 2,000 元。"),
        ("再往上", "20 万元以上车型，光内存一项成本涨幅超过千元。"),
        ("一句话", "毛利一万出头的车，多出八百块，不是小数。"),
    ]
    y = 0.462
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.196, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图1_四个数字")


def fig2():
    fig, ax = page(
        "一颗芯片上车的四道关",
        "从送样到量产，通常 2—3 年",
        source="来源：21ic 及行业技术资料，转引自三个皮匠报告 2026-09。",
        punch="涨价窗口只有一两年，认证要三年——这就是换不掉的原因。",
        foot="说明：为行业通行流程与周期，不同车厂与不同品类（芯片 / 电容 / 传感器）快慢不一。")

    flow(ax, [
        ("送样", "样件 + 规格书", NAVY),
        ("可靠性测试", "高低温 / 振动 / 寿命", RED),
        ("PPAP 提交", "量产件批准文件", TEAL),
        ("客户审厂", "车厂与一级供应商", SLATE),
    ], y=0.640, x0=0.045, w=0.209, h=0.120, gap=0.025)

    card(ax, 0.045, 0.300, 0.900, 0.270, LIGHT, face=PALE)
    ax.text(0.068, 0.542, "过了认证，还有第二道：供货 5—10 年", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.524, 0.524], color=LIGHT, linewidth=0.9, zorder=7)
    rows = [
        ("要求", "车厂要保证车型停产十年后，还能买到同一颗料来修。"),
        ("结果", "换料号不是签采购单，是从送样重新走一遍，两年以上才能量产。"),
        ("对供应商", "你越贵，我越换不掉你——这叫时间护城河。"),
        ("对国产", "性能追上不等于份额追上，中间隔的是认证时间。"),
    ]
    y = 0.492
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=RED, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.180, y, text, fontsize=7.2, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.044

    save(fig, "图2_认证的四道关")


def fig3():
    fig, ax = page(
        "两个数量级的差距",
        "同样一百万颗，允许坏几颗",
        source="来源：中国汽车报网 2026-11-30 对芯海科技许煜东的采访。",
        punch="手机死机重启一下，车在高速上死机不是重启的事。",
        foot="说明：ppm 为百万分之一；消费级取 200—300 ppm 区间中值表述。")

    columns(ax, [
        ("消费级", SLATE, "200—300 ppm",
         "每一百万颗里，\n有 200 到 300 颗\n会出问题。\n\n手机、家电用的\n就是这一档。",
         "代价", "死机重启一下，\n用户自己就解决了。"),
        ("车规门槛", NAVY, "低于 1 ppm",
         "每一百万颗里，\n只允许 1 颗出问题。\n\n而且要在零下 40 度\n到零上 125 度\n连续跑十几年。",
         "考的是", "不是性能，是\n第 8 年还一样。"),
        ("头部承诺", RED, "0.5 ppm",
         "国际头部企业\n对客户的书面承诺，\n比门槛再严一倍。\n\n这个数字背后是\n十几年数据积累。",
         "差距", "不是设计出来的，\n是跑出来的。"),
    ], y=0.235, h=0.470, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_两个数量级的差距")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
