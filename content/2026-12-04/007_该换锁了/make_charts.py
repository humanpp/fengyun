# -*- coding: utf-8 -*-
"""《AI 帮量子计算找漏洞，为什么现在就要换锁》配套图表

事实口径（科创板日报/财联社 2026-12-03；中国证券网 2026-12-04；Gartner）：
  · Anthropic 11-30 公开 4 篇论文、541 页。
  · 12-02 NSA 声明 + 八大科技巨头联署。
  · 美国 2027 / 2030；欧盟 2030；中国 NGCC 首轮评估 2027-06。
  · NGCC 119 个方案（84 公钥 + 35 杂凑）；Q-Day 2029—2035。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "541 页论文，引出同一天两次表态",
        "2026 年 11 月 30 日—12 月 2 日",
        source="来源：Anthropic 2026-11-30；NSA 与八家科技企业声明 2026-12-02。",
        punch="没有任何一个密码系统被真正破解。",
        foot="说明：论文所述为「渐近更快」的理论算法，非可运行的工程破译。")

    kpi_row(ax, [
        ("论文总量", "541页", "4 篇，附形式化证明", NAVY),
        ("NGCC 候选方案", "119个", "84 公钥 + 35 杂凑", TEAL),
        ("Q-Day 共识窗口", "2029-2035", "业界判断，非预测", RED),
    ], x0=0.045, y=0.590, w_each=0.270, h=0.150, gap=0.030)

    card(ax, 0.045, 0.320, 0.900, 0.195, LIGHT, face="white")
    ax.text(0.068, 0.482, "动的是地基，不是门锁", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.464, 0.464], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.424, "ML-KEM 与 ML-DSA 依赖 Module-LWE、Module-SIS 等格问题；",
            fontsize=8.0, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.372, "论文触及的正是这类数学假设——而不是哪个产品。",
            fontsize=7.9, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_三个数")


def fig2():
    fig, ax = page(
        "换一把锁，要走四步",
        "每一步以年计，合计约十年",
        source="来源：NIST、欧盟委员会、国家密码管理局公开时间表整理。",
        punch="等到 Q-Day 再动手，就已经晚了十年。",
        foot="说明：周期为行业一般估计，非官方工期承诺。")

    flow(ax, [
        ("定标准", "公开征集\n公开攻击 3—5 年", SLATE),
        ("做产品", "芯片、系统\n数据库都要改", NAVY),
        ("试点", "性能损失多大\n老设备跑不跑得动", TEAL),
        ("全量替换", "最难的一步\n不知道老设备在哪", RED),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "各国官方时间表", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("2027", "美国国安系统新采购设备需支持后量子算法；中国 NGCC 首轮评估完成"),
        ("2030", "美国联邦关键业务系统、欧盟高风险应用完成迁移"),
        ("本质", "这两个年份是「改造必须完成」的时间，不是「威胁到来」的时间"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.6, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.146, y, text, fontsize=6.9, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_换锁要多久")


def fig3():
    fig, ax = page(
        "两条路：换锁，还是换门",
        "PQC 靠数学，QKD 靠物理",
        source="来源：NIST PQC 标准文本；EuroQCI 计划；国家密码管理局 NGCC 征集公告。",
        punch="现实答案是两条腿走路：一个铺得开，一个守得住。",
        foot="说明：两者并非替代关系，多数国家选择并行推进。")

    columns(ax, [
        ("第一条路", NAVY, "PQC 后量子密码",
         "· 换一把更复杂的锁\n"
         "· 仍是数学难题，量子也算不动\n"
         "· 格密码、多变量、编码、哈希\n"
         "· 能在现有计算机上跑，不用换硬件",
         "软肋", "安全性仍建立在\n「某问题很难」之上"),
        ("第二条路", TEAL, "QKD 量子密钥分发",
         "· 换一种物理原理\n"
         "· 用光子量子态传密钥\n"
         "· 有人窃听，量子态就变\n"
         "· 不依赖数学假设",
         "软肋", "要专用链路、成本高\n不能直接替换互联网加密"),
    ], y=0.350, h=0.400, x0=0.045, gap=0.024, w=0.443)

    save(fig, "图3_两条路")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
