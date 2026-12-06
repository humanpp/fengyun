# -*- coding: utf-8 -*-
"""《你每天扔的塑料袋，原料价格一年涨了六成》配套图表

事实口径（生意社 2026-12-04，第 48 周 11-30 至 12-04）：
  · PP 拉丝 +7.73% 周、+59.72% 同比；LLDPE +5.47%、+43.25%。
  · PET +2.17%、+46.52%；PVC +1.18%、+16.22%。
  · WTI 原油 +1.54% 周、+43.10% 同比。
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))
from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns, kpi_row, hbars)


def fig1():
    fig, ax = page(
        "四种塑料，同比涨了多少",
        "2026 年 12 月第一周的同比涨幅（%）",
        source="来源：生意社 2026-12-04，第 48 周（11-30 至 12-04）价格。",
        punch="四种最常见的塑料，同比涨幅从 16% 到 60%。",
        foot="说明：同比以上年同期为基数，去年基数偏低会放大同比数字。")

    hbars(ax, [
        ("PP（拉丝）", 59.72, RED),
        ("PET", 46.52, NAVY),
        ("LLDPE", 43.25, NAVY),
        ("PVC", 16.22, SLATE),
    ], x_right=0.800, y_top=0.740, step=0.076, bar_h=0.058,
        value_fmt="+{:.2f}%", label_size=8.6, value_size=10.4, scale=59.72)

    card(ax, 0.045, 0.285, 0.900, 0.170, LIGHT, face="white")
    ax.text(0.068, 0.427, "PP 一周涨 7.73%，一吨涨了 733 元", fontsize=8.6,
            color=DARK, weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.409, 0.409], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.371, "同期 WTI 原油同比 +43.10%——塑料涨得比油更多，说明还叠加了供给与补库。",
            fontsize=7.6, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.323, "原料涨了六成，你去超市却毫无感觉。",
            fontsize=7.9, color=RED, weight="bold", ha="left", va="center", zorder=7)

    save(fig, "图1_四种塑料")


def fig2():
    fig, ax = page(
        "被摊薄的成本",
        "为什么六成的涨幅，你感觉不到",
        source="来源：生意社 2026-12-04；按克重与用量的算术推算。",
        punch="一个袋子多 1.5 分钱，一个餐盒多 6 分钱。",
        foot="说明：推算随袋型、克重差异较大，不代表具体产品。")

    flow(ax, [
        ("原料涨 5%", "薄利制品\n利润被吃光", RED),
        ("单件摊薄", "一吨料\n做二十万个袋", NAVY),
        ("终端无感", "一个袋子\n多 1.5 分钱", SLATE),
        ("变薄减配", "袋子变薄\n餐盒变薄", TEAL),
    ], y=0.620, x0=0.045, w=0.209, h=0.110, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.330, 0.900, 0.200, LIGHT, face="white")
    ax.text(0.068, 0.502, "但有三类人躲不过", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.484, 0.484], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("做薄制品的", "塑料袋、一次性餐具、包装膜，原料占成本七成以上。"),
        ("做农膜的", "有季节性，春耕前必须备货，涨了也得买。"),
        ("做出口的", "报价按签单时的料价算，交货要两三个月。"),
    ]
    y = 0.444
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.176, y, text, fontsize=6.9, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.042

    save(fig, "图2_为什么没感觉")


def fig3():
    fig, ax = page(
        "这一轮涨价会传到哪",
        "短期变薄，中期替代，长期集中",
        source="来源：行业公开信息与成本结构整理。",
        punch="所有原材料涨价周期的共同结局：先洗牌，再集中。",
        foot="说明：本图为机制推演，非行业统计。")

    columns(ax, [
        ("短期", RED, "变薄",
         "· 袋子变薄\n"
         "· 餐盒壁变薄\n"
         "· 瓶子变薄\n"
         "· 价格不动，东西少了",
         "特点", "最直接的\n成本出口"),
        ("中期", NAVY, "替代",
         "· 纸包装替代塑料\n"
         "· 可降解材料进场\n"
         "· 前提是成本接近\n"
         "· 塑料一涨，经济性出来",
         "特点", "替代不是\n环保驱动"),
        ("长期", TEAL, "集中",
         "· 小厂扛不住\n"
         "· 订单往大厂走\n"
         "· 大厂有长协与套保\n"
         "· 成本更稳",
         "特点", "先洗牌\n再集中"),
    ], y=0.355, h=0.400, x0=0.045, gap=0.0245, w=0.287)

    save(fig, "图3_涨价传到哪")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
