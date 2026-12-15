# 边区政府（CHN）国策树 · 策划案 v0.1

> 对象：`common/national_focus/OTM_CHN.txt` → `CHN_focus_tree`
> 版本目标：0.3.0「燎原星火」可玩内容
> 本文只谈**效果设计**与配套系统，节点 ID / 坐标沿用现有文件，不重命名。

---

## 0. 一句话定位

1962 年的边区政府不是"国家"，是一块**被三国夹在中间的根据地**：工业靠苏联援助、兵源靠土改红利、合法性靠延安叙事、生存靠日本和国民党互相牵制。所以这棵树的主轴不是"变强"，而是**用有限资源把一个根据地改造成能发动全国战争的政权**。

**阶段节奏**：新疆阶段从 1962 年开局到「全疆一统」，时间上对应俄罗斯军阀的大动乱，新疆预计可在 1964 年前统一。全疆统一后进入收服其余军阀的阶段，时间上对应俄罗斯的地区阶段。

**开局国家精神**：「边区政府」（`CHN_border_government`）由 CHN 的国家历史赋予，效果为稳定度 +5%、消费品需求修正 −3%、科研速度 −5%。

三条资源曲线，对应三个分支：

| 资源 | 来源 | 消耗方式 |
|---|---|---|
| **政治点 / 稳定度** | 清洗、整风、组织建设 | 换取建设速度与动员能力 |
| **工业 / 装备** | 苏联援助 + 修械厂 + 五年计划 | 换成军队与后续战役 |
| **人力 / 战争支持** | 土改、动员、民族政策 | 换成师与战争借口 |

---

## 1. 现状盘点

现有 16 个节点，除根节点外 `completion_reward` 全空：

```
CHN_xue_man_gong 雪满弓 (root, cost 3, 触发 CHN_start.1)
├── CHN_chongzu_menggu_zhibu 重组蒙古支部
├── CHN_tongyi_jundui_zhihui 统一军队指挥
└── CHN_zhiding_weilai_jihua 指定未来计划
    └── CHN_new_five_year_plan 五年计划
        ├── CHN_junshi_kexueyuan 军事科学院
        └── CHN_xiurong_gongchang 修械工厂
            ├── CHN_dongyuan_mingzhong 动员民众
            ├── CHN_qingxi_neijian 清洗内奸
            └── CHN_gongchang_xiaolv 工厂效率
                └── CHN_kaishi_xingdong 开始行动
                    ├── CHN_nanjiang_feihuan 南疆…
                    └── CHN_daducaizhe 大独裁者
                        └── CHN_quanjiang_yitong 全疆一统
```

实际前置链（比坐标看起来更严）：

- `五年计划` ← 蒙古支部 + 统一指挥 + 未来计划（三个都要）
- `军事科学院` / `修械工厂` ← `五年计划`
- `动员民众` / `清洗内奸` / `工厂效率` ← **同时要求** `军事科学院` + `修械工厂`
- `开始行动` ← 上述三个
- `南疆` / `大独裁者` ← `开始行动`
- `全疆一统` ← `南疆` + `大独裁者`

这条链很"线性"，16 个节点实际只能按顺序点，缺少分叉。**建议拆开**：三个第三层节点改成"只要任一前置"，让玩家有取舍（详见 §4.3）。

---

## 2. 设计目标与约束

1. **规模对得上**：1962 年 CHN 只有 2 个科研槽、3 个师（`CCP_start.txt`）、工业近乎为零（见 `history/countries/CHN - P.R.China.txt`）。国策给的东西必须"小而实"，不能照抄 WRS 的 +15% 全军。
2. **必须能接上 WRS**：库兹涅佐夫线打赢 2WRW 后，苏联是边区政府唯一的外援。国策里要留出"苏援"接口，而不是自己凭空造工业。
3. **不抢 2WRW 的戏**：中国线的时间窗是 1962–1968 左右，德国那边是主线。中国树不应要求玩家等苏联。
4. **每条分支都要有代价**：TNO 的味道来自"选择"，纯正面奖励会显得廉价。建议每个大节点都带一个负面或机会成本。

---

## 3. 建议引入的三个机制

### 3.1 苏联援助（`CHN_soviet_aid`）

一条 0–100 的变量，跟 WRS 的关系与 2WRW 进度挂钩。

```hoi4
# common/scripted_effects/OTM_CHN_scripted_effects.txt
CHN_monthly_soviet_aid = {
    if = {
        limit = { has_country_flag = CHN_soviet_aid_unlocked }
        add_to_variable = { CHN_soviet_aid = 1 }
        if = {
            limit = { check_variable = { CHN_soviet_aid > 60 } }
            add_equipment_to_stockpile = { type = infantry_equipment amount = 100 }
        }
    }
}
```

- 解锁条件：`CHN_new_five_year_plan` 完成 或 WRS 已统一
- 每月 +1，超过阈值换装备／工厂
- 动态修正 `CHN_soviet_aid_modifier` 把变量映射成 `industrial_capacity_factory`、`production_speed_buildings_factor`

### 3.2 边区经济（GDP 增速）

直接用 TNO 现成接口，不新造轮子：

```hoi4
set_temp_variable = { gdp_growth_temp = 2 }
econ_gdp_growth_change = yes
update_economy_tab = yes
```

再配一个 `CHN_border_economy` 动态修正（消费品 −5%、建筑速度 +5%），变量 `chn_consumer_goods` / `chn_build_speed`。

### 3.3 民族与宗教（稳定度 ↔ 人力）

新疆是多民族地区，建议做成**双向**机制：

- 走"压制"路线：`add_stability`，但 `add_manpower` 打折、游击队风险上升
- 走"统战"路线：`add_manpower`、`add_popularity`，但 `add_stability` 下降、需要政治点维持

用一个变量 `CHN_ethnic_policy`（-100 压制 / +100 统战）驱动两个动态修正即可，不必做独立 GUI。

---

## 4. 逐节点效果表

成本换算：`cost 3 ≈ 21 天`、`cost 4 ≈ 28 天`、`cost 5 ≈ 35 天`。
数值基线：3 成本 ≈ 25 政治点 / 0.03 稳定度 / 500 人力 / 1 个科技加成。

### 4.1 根与第一层

| 节点 | 成本 | 前置 | 效果 | 为什么 |
|---|---|---|---|---|
| `CHN_xue_man_gong` 雪满弓 | 3 | — | `add_political_power = 25`<br>`add_stability = 0.02`<br>`country_event = { id = CHN_start.1 days = 1 }` | 开局定调，触发朱德在迪化的开场事件 |
| `CHN_chongzu_menggu_zhibu` 重组蒙古支部 | 3 | 根 | `add_manpower = 500`<br>`add_war_support = 0.03`<br>`set_country_flag = CHN_mongol_bureau` | 解锁决议「支援内蒙古游击队」；不直接给师，给**人力资源 + 一个情报/游击接口** |
| `CHN_tongyi_jundui_zhihui` 统一军队指挥 | 3 | 根 | `army_experience = 25`<br>`add_ideas = CHN_unified_command` | 新想法：`army_org_factor = 0.05`、`planning_speed = 0.05`。小国军队靠组织度而不是装备 |
| `CHN_zhiding_weilai_jihua` 指定未来计划 | 3 | 根 | `add_political_power = 50`<br>`add_tech_bonus = { name = CHN_plan bonus = 0.5 uses = 1 category = industry }` | 三个分支里的"软"选项：换政治点与一次工业加速 |

> 第一层三选一的感觉靠 `mutually_exclusive` 也可以做，但**不建议**：这棵树只有 16 个节点，互斥会让内容更少。建议三者**全可点**，但成本递增（3/3/4）。

### 4.2 第二层：五年计划

| 节点 | 成本 | 前置 | 效果 | 为什么 |
|---|---|---|---|---|
| `CHN_new_five_year_plan` 五年计划 | 5 | 上述三节点 | `set_temp_variable = { gdp_growth_temp = 2 }` + `econ_gdp_growth_change = yes`<br>`617 = { add_extra_state_shared_building_slots = 2 }`<br>`every_owned_state = { add_extra_state_shared_building_slots = 1 }`<br>`add_ideas = CHN_five_year_plan`<br>`update_economy_tab = yes` | 全树的"引擎"。给的是**槽位**而不是现成工厂——玩家得自己决定造什么，符合"穷国规划" |

新想法 `CHN_five_year_plan`：`industrial_capacity_factory = 0.05`、`consumer_goods_use_modifier = -0.05`、`production_speed_buildings_factor = 0.05`。

### 4.3 第三层：五条平行分支（建议按坐标修正前置）

| 节点 | 成本 | 前置 | 效果 | 为什么 |
|---|---|---|---|---|
| `CHN_junshi_kexueyuan` 军事科学院 | 4 | 五年计划 | `add_tech_bonus = { name = CHN_academy bonus = 0.75 uses = 2 category = land_doctrine }`<br>`army_experience = 35`<br>`add_research_slot = 1` | 唯一给科研槽的节点，作为"军事现代化"的象征；放在这里比放军事学院更值 |
| `CHN_xiurong_gongchang` 修械工厂 | 4 | 五年计划 | `617 = { add_building_construction = { type = arms_factory level = 1 instant_build = yes } }`<br>`add_equipment_to_stockpile = { type = infantry_equipment amount = 1000 }`<br>`add_equipment_to_stockpile = { type = artillery_equipment amount = 200 }` | 直接给 1 座军工厂偏强，但边区政府历史上确实靠"修械所"起家；用 4 成本换 1 厂是合理价 |
| `CHN_dongyuan_mingzhong` 动员民众 | 4 | 军事科学院 + 修械工厂（建议改为任一） | `add_manpower = 2000`<br>`add_war_support = 0.05`<br>`add_popularity = { ideology = communist popularity = 0.03 }`<br>`add_ideas = CHN_mass_mobilization`（可选，`conscription_factor = 0.02`、`training_time_factor = 0.05`） | 人力 + 战争支持，为后续战役铺路 |
| `CHN_qingxi_neijian` 清洗内奸 | 3 | 军事科学院 + 修械工厂（建议改为任一） | `add_stability = 0.08`<br>`add_political_power = -50`<br>`add_manpower = -500` | **唯一带明确代价的节点**：用政治点和人力换稳定度。TNO 的"选择感"就靠这种取舍 |
| `CHN_gongchang_xiaolv` 工厂效率 | 4 | 修械工厂 | `add_to_variable = { chn_factory_efficiency = 0.1 }`<br>`add_to_variable = { chn_line_change = 0.1 }`<br>`add_dynamic_modifier = { modifier = CHN_industry }` | 走"效率流"而不是"堆厂流"；与修械工厂二选一的感觉，但都放开也行 |

### 4.4 第四层：开始行动

| 节点 | 成本 | 前置 | 效果 | 为什么 |
|---|---|---|---|---|
| `CHN_kaishi_xingdong` 开始行动 | 5 | 清洗内奸 + 动员民众 + 工厂效率 | `set_country_flag = CHN_campaign_ready`<br>`add_war_support = 0.1`<br>`country_event = { id = CHN_start.5 days = 1 }`<br>解锁决议组「新疆战役」 | 全树的闸门：在此之前只能建设，之后才能动武 |

### 4.5 第五层：新疆战役与终局

| 节点 | 成本 | 前置 | 效果 | 为什么 |
|---|---|---|---|---|
| `CHN_nanjiang_feihuan` 南疆 | 3 | 开始行动 | 对南疆军阀/马家军 `create_wargoal` 或 `declare_war_on`；`add_equipment_to_stockpile` 一批<br>`country_event = { id = CHN_start.6 days = 1 }` | 第一场实战，规模控制在 2–3 个师 |
| `CHN_daducaizhe` 大独裁者 | 3 | 开始行动 | `add_political_power = 100`<br>`add_stability = 0.1`<br>`add_popularity = { ideology = communism popularity = 0.05 }`<br>`add_ideas = CHN_one_party_rule` | 政治集权路线：短期强，长期要靠稳定度维持；与"清洗内奸"形成叙事呼应 |
| `CHN_quanjiang_yitong` 全疆一统 | 5 | 南疆 + 大独裁者 | 合并新疆：`annex_country` / `add_state_core`<br>`set_cosmetic_tag = CHN_unitied`<br>`country_event = { id = CHN_start.10 days = 1 }` | 阶段性结局，也是 0.3.0 的收尾点 |

### 4.6 建议新增的 4 个节点（可选）

| 新节点 | 位置 | 成本 | 效果 | 理由 |
|---|---|---|---|---|
| `CHN_zhongsu_yuanzhu` 中苏同盟 | 五年计划 → 军事科学院之间 | 4 | `set_country_flag = CHN_soviet_aid_unlocked`<br>`add_dynamic_modifier = { modifier = CHN_soviet_aid_modifier }`<br>与 WRS 建交/入阵营的决议 | 把 §3.1 的机制接进树里 |
| `CHN_minzu_zhengce` 民族政策 | 清洗内奸 旁 | 3 | 二选一：`set_variable = { CHN_ethnic_policy = 100 }`（统战）或 `-100`（压制） | 给 §3.3 一个树内入口 |
| `CHN_kangda` 抗日军政大学 | 军事科学院 旁 | 3 | `add_tech_bonus`（ infantry 0.5/2）+ `army_experience = 20` | 补足"干部培养"叙事，成本低 |
| `CHN_beifang_junqu` 北方军区 | 开始行动 旁 | 4 | `add_ideas = CHN_northern_command`（`army_core_defence_factor` 等） | 为对日作战预留 |

---

## 5. 与事件 / 决议的联动

现有 `CHN_start.1–10` 是空壳事件，建议一一绑到节点：

| 事件 | 绑定节点 | 用途 |
|---|---|---|
| `CHN_start.1` | 雪满弓 | 1962 开局叙事（朱德接棒） |
| `CHN_start.2–4` | 三个第一层节点 | 分支小故事 |
| `CHN_start.5` | 开始行动 | 战役动员讲话 |
| `CHN_start.6–9` | 南疆 / 大独裁者 | 战役与政治事件 |
| `CHN_start.10` | 全疆一统 | 阶段结局 |

决议组建议（`common/decisions/`）：

- **新疆战役**（`CHN_campaign_*`）：需要 `CHN_campaign_ready`，cost 政治点，逐步吞并南疆军阀
- **苏联援助**（`CHN_soviet_aid_*`）：每月一次，消耗 `CHN_soviet_aid` 变量换装备
- **民族政策**（`CHN_ethnic_*`）：切换 `CHN_ethnic_policy`

---

## 6. 数值基线（对齐 WRS 线）

| 项目 | WRS 线参考 | CHN 建议 | 理由 |
|---|---|---|---|
| 单节点政治点 | 25–100 | 25–50 | CHN 政治点产出低 |
| 稳定度 | 0.05 | 0.02–0.08 | 小国波动大 |
| 战争支持 | 0.05–0.2 | 0.03–0.1 | 避免开局就能总动员 |
| 科研槽 | 1–3 | 仅 +1（军事科学院） | 与 2 个初始槽匹配 |
| 工厂 | 3–6 / 树 | 1–2 | 边区政府工业基础极弱 |
| 师 | 8 起始 | 战役后 12–15 | 靠动员与缴获，不靠国策白给 |

---

## 7. 实现清单

1. `common/national_focus/OTM_CHN.txt`：填 `completion_reward`，修正 5 个节点的 `prerequisite`，补 `icon`
2. `common/ideas/OTM_CCP.txt`：定义开局精神 `CHN_border_government`，以及 `CHN_unified_command`、`CHN_five_year_plan`、`CHN_mass_mobilization`、`CHN_one_party_rule`、`CHN_northern_command`
3. `common/dynamic_modifiers/OTM_chn_dynamic_modifiers.txt`：`CHN_industry`、`CHN_soviet_aid_modifier`、`CHN_border_economy`、`CHN_ethnic_policy_modifier`
4. `common/scripted_effects/OTM_CHN_scripted_effects.txt`：苏援月度结算、民族政策切换
5. `common/decisions/OTM_CHN_decisions.txt` + `categories/OTM_CHN_category.txt`：三个决议组
6. `events/TNO_CHN_events.txt`：`CHN_start.1–10` 填内容
7. `localisation/simp_chinese/OTM_CHN_l_simp_chinese.yml`：所有新键（**记得 UTF-8 BOM**）
8. `interface/OTM-goals.gfx`：新图标，或先用 `GFX_focus_generic_*`

图标建议（现成可复用）：

- 雪满弓 → `GFX_focus_generic_military_mission`
- 五年计划 → `GFX_focus_generic_industry`
- 军事科学院 → `GFX_focus_generic_teach_the_sciences`
- 修械工厂 → `GFX_focus_generic_houses_to_factories`
- 清洗内奸 → `GFX_focus_generic_propaganda`
- 全疆一统 → `GFX_goal_generic_victory`

---

## 8. 风险与待定

1. **`CHN_nanjiang_feihuan` / `CHN_daducaizhe` 的语义**我按字面理解（南疆行动 / 集权路线），如果原意不同，效果要重排。
2. **对日作战是否属于本树**：现有树止于"全疆一统"。若 0.3.0 要做到"收复全部失地"，需要再加 5–8 个节点的"东进/抗日"子树，建议放到 0.4.0。
3. **与 TNO 法律的耦合**：CHN 现在挂了一整套 `tno_*` 法律。国策里的稳定度/消费品效果要避免和法律的动态修正打架，建议先跑一遍数值再看。
4. **WRS 联动强度**：如果苏联太强，CHN 线会变成"等爹"；如果太弱，又打不动日本。建议苏援只在 2WRW 胜利后开放，且上限固定。
