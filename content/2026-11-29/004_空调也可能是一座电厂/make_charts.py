# -*- coding: utf-8 -*-
"""
《你家的空调，可能会被当成一座电厂》配套图表

事实口径：
  · 国家发改委就首个国家级电力零售规则征求意见，首次将虚拟电厂纳入经营主体
    （北极星电力网 2026-11 报道）。
  · 广西《加快推进广西虚拟电厂发展方案》：2030 年聚合调节能力不低于 100 万千瓦。
  · 陕西：光伏机制电量 70%、风电 65%。
"""
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit")))

from chart_kit import (NAVY, RED, GRAY, SLATE, LIGHT, DARK, PALE, TEAL,
                       page, save, card, flow, columns)


def fig1():
    fig, ax = page(
        "虚拟电厂不是电厂，是调度能力",
        "把分散的可调负荷聚起来，像一座电厂那样接受调度",
        source="来源：基于公开报道的机制说明。国家层面零售规则仍在征求意见阶段。",
        punch="少用一座电厂的电，效果和新建一座电厂是一样的。",
        foot="事实来源：国家发改委电力零售规则征求意见稿首次将虚拟电厂纳入经营主体，"
             "据北极星电力网 2026-11 报道。")

    flow(ax, [
        ("分散资源", "空调、电动车、储能\n工厂可中断负荷", GRAY),
        ("聚合平台", "统一计量、统一报价\n统一接受调度", NAVY),
        ("电网调度", "削峰填谷\n平衡波动", TEAL),
        ("收益回流", "市场付费\n分给资源方", RED),
    ], y=0.590, x0=0.045, w=0.200, h=0.140, gap=0.025, arrow_color=GRAY)

    card(ax, 0.045, 0.285, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.470, "一个具体的场景", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.468, 0.468], color=LIGHT, linewidth=0.9, zorder=7)
    ax.text(0.068, 0.412, "夏天用电高峰，电网快撑不住。传统做法是启动备用火电厂多发电；",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.374, "虚拟电厂的做法是：一千户空调调高 1 度、几百辆车晚充半小时、",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)
    ax.text(0.068, 0.336, "几家工厂停一会儿非关键设备——加起来等于少用一座小型电厂的电。",
            fontsize=7.8, color=SLATE, ha="left", va="center", zorder=7)

    save(fig, "图1_虚拟电厂是什么")


def fig2():
    fig, ax = page(
        "三类资源，三种难度",
        "能跑起来的，往往是「调节不影响体验」的场景",
        source="来源：基于公开信息的机制梳理。",
        punch="便宜的背后，是让渡了一部分控制权。",
        foot="说明：本图为资源类型的定性对比，不含具体项目的容量与收益数据。")

    columns(ax, [
        ("工商业负荷", NAVY, "最容易聚合",
         "· 主体少、单个容量大\n"
         "· 空调、空压机、可中断产线\n"
         "· 有专职人员对接，合同清晰\n"
         "· 调节对生产的影响可测算",
         "难度", "低。已有成熟的需求响应\n试点经验。"),
        ("储能与充电", TEAL, "天然适合",
         "· 充放电时间本来就可调\n"
         "· 储能调峰不影响用户体感\n"
         "· 电动车可做有序充电\n"
         "· 计量与结算接口现成",
         "难度", "中低。取决于价差\n是否足以覆盖损耗。"),
        ("居民负荷", RED, "最难持续",
         "· 单户容量小，聚合成本高\n"
         "· 让空调被远程调节，体验敏感\n"
         "· 补偿金额小，参与意愿低\n"
         "· 合同与计量都更复杂",
         "难度", "高。多停留在试点，\n难成规模。"),
    ], y=0.330, h=0.400, x0=0.045, gap=0.018, w=0.290)

    save(fig, "图2_三类可聚合资源")


def fig3():
    fig, ax = page(
        "钱怎么流转",
        "电网付费给聚合商，聚合商分给资源方",
        source="来源：基于公开市场规则的机制说明。",
        punch="资源方拿到的钱，够不够让他愿意让渡控制权，是成败关键。",
        foot="说明：本图为收益链条的结构说明，不涉及具体价格与分成比例。")

    flow(ax, [
        ("市场付费", "现货与辅助服务\n支付调节费用", NAVY),
        ("聚合商", "统一对接电网\n承担考核风险", TEAL),
        ("资源方", "按贡献拿补偿\n让渡部分控制权", RED),
    ], y=0.590, x0=0.080, w=0.250, h=0.140, gap=0.065, arrow_color=GRAY)

    card(ax, 0.045, 0.285, 0.900, 0.230, LIGHT, face="white")
    ax.text(0.068, 0.488, "签约前该问清楚的四件事", fontsize=8.6, color=DARK,
            weight="bold", ha="left", va="center", zorder=7)
    ax.plot([0.068, 0.922], [0.468, 0.468], color=LIGHT, linewidth=0.9, zorder=7)

    rows = [
        ("范围", "哪些设备可被调节，什么条件下调。"),
        ("频率", "一天最多几次，一次最多多久。"),
        ("补偿", "按什么计量、什么标准结算、多久到账。"),
        ("退出", "不想参与了，怎么退、有无违约成本。"),
    ]
    y = 0.428
    for tag, text in rows:
        ax.text(0.068, y, tag, fontsize=7.8, color=NAVY, weight="bold",
                ha="left", va="center", zorder=7)
        ax.text(0.140, y, text, fontsize=7.4, color=SLATE,
                ha="left", va="center", zorder=7)
        y -= 0.040

    save(fig, "图3_钱怎么流转")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("done ->", os.path.dirname(os.path.abspath(__file__)))
