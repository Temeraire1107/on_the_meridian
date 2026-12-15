# 统一新疆之后的国策路线 · 策划案 v0.1

> 承接 `CHN_focus_tree` 的 `CHN_quanjiang_yitong`（全疆一统）
> 对应版本：0.3.0「燎原星火」主体 + 0.4.0 收尾
> 前置阅读：`OTM_CHN_focus_design.md`

---

## 0. 三个前提

1. **时间尺度**：新疆阶段的时间定位参照俄罗斯军阀的大动乱，预计可在 1964 年前完成全疆统一。此后收服其余军阀的时间定位参照俄罗斯的地区阶段。出疆到抗战预留 3–4 年，建国预留 1–2 年。
2. **一条线三棵树**：`CHN_northwest`（出疆）→ `CHN_gaw`（大东亚战争）→ `CHN_founding`（建国）。
3. **国策只解锁与加成，战争交给决议**。国策直接 `declare_war_on` 会把节奏锁死，也会让玩家在没准备好的时候被迫开战。国策给战争目标（`create_wargoal`）+ 加成，宣战时机由玩家决定。

---

## 1. 阶段总表

| 阶段 | 树 | 起 | 止 | 核心问题 |
|---|---|---|---|---|
| 一 | `CHN_focus_tree` | 1962 | 全疆一统（预计可在 1964 年前） | 活下去、把根据地变成政权 |
| 二 | `CHN_northwest` | 全疆一统 | 控制西北 | **出得去吗**——河西走廊与马家军 |
| 三 | `CHN_gaw` | 西北在手 | 日本投降 | **打得赢吗**——大东亚战争 |
| 四 | `CHN_founding` | 战争结束 | 结局 | **建得成吗**——建国与接班 |

---

## 2. 阶段二：`CHN_northwest`（出师西北）

### 2.1 结构

```
CHN_nw_march_out 出师西北 (root)
├── CHN_nw_hexi_corridor 河西走廊
│   └── CHN_nw_lanzhou 兰州
│       └── CHN_nw_huining 会宁
│           └── CHN_nw_yanan 延安
│               ├── CHN_nw_shaanxi 陕北苏区
│               └── CHN_nw_jinsui 晋绥通道
├── CHN_nw_ma_policy 马家军善后（剿 / 抚）
└── CHN_nw_united_front 统一战线（二选一，与 CHI）
        └── CHN_nw_north_china 东出华北 → load CHN_gaw
```

### 2.2 节点表

| 节点 | 成本 | 前置 | 效果 | 叙事 |
|---|---|---|---|---|
| `CHN_nw_march_out` 出师西北 | 4 | 全疆一统 | `add_war_support = 0.05`<br>`create_wargoal = { type = annex_everything target = QIN }`<br>`set_country_flag = CHN_march_out` | 出疆第一步。**QIN = 马家军**，据青海＋甘肃（不含玉树、兰州、天水） |
| `CHN_nw_hexi_corridor` 河西走廊 | 4 | 出师西北 | 核心化 **2427 酒泉 / 764 武威 / 604 海西 / 906 西宁**<br>`build_railway`（等级 2）<br>`add_equipment_to_stockpile` 一批<br>`add_ideas = CHN_supply_corps` | 打下走廊并把它变成补给线，比多占两座城重要 |
| `CHN_nw_lanzhou` 兰州 | 5 | 河西走廊 | `create_wargoal = { target = GAN }`<br>占领 1302 后：`add_building_construction` 2 座民用工厂 + `econ_gdp_growth_change` | **兰州（1302）与天水（283）在 `GAN`＝日本西北方面军手里**，得先打下来 |
| `CHN_nw_longdong` 陇东通道 | 4 | 兰州 | 核心化 **2424 庆阳 / 2425 平凉 / 2426 银川**<br>`build_railway` | 陇东与宁夏是通往陕北的必经之路，同样在 GAN 手里 |
| `CHN_nw_huining` 会宁 | 3 | 陇东通道 | `add_stability = 0.05`<br>`add_political_power = 50`<br>`country_event = { id = CHN_start.6 }` | 会宁会师的意象：三路力量在此汇合 |
| `CHN_nw_yanan` 延安 | 5 | 会宁 | `create_wargoal = { target = SHX }`<br>占领 **622 延安** 后 `add_state_core = 622`、`add_stability = 0.1`、`add_war_support = 0.05`<br>`add_ideas = CHN_yanan_legacy` | **延安在 `SHX`（阎系山西）手里**，不是空城，必须打下来 |
| `CHN_nw_shaanxi` 陕北苏区 | 4 | 延安 | `add_manpower = 3000`<br>`add_ideas = CHN_mass_mobilization` | 老区的人力红利 |
| `CHN_nw_jinsui` 晋绥通道 | 4 | 延安 | `create_wargoal = { target = SHX }`（山西方向）<br>`add_equipment_to_stockpile`<br>`set_country_flag = CHN_jinsui_open` | 从陕北进山西，是东出华北的跳板 |
| `CHN_nw_ma_policy` 马家军善后（A：剿） | 4 | 河西走廊 | `add_war_support = 0.1`<br>`add_stability = 0.03`<br>`add_manpower = -500`<br>青海各州 `add_state_core` 立即生效 | 打完之后的处置：清洗旧势力，稳但失人心与人力 |
| `CHN_nw_ma_policy_b` 马家军善后（B：抚） | 4 | 河西走廊 | `add_stability = -0.05`<br>`add_political_power = -50`<br>青海各州 `add_state_core` 延后（走后续事件） | 保留马家旧部换取平稳接收，省兵但留后患（可加事件反噬） |
| `CHN_nw_united_front` 统一战线（A：合作） | 5 | 延安 | 与 CHI 停战/同盟<br>`add_opinion_modifier`<br>`set_country_flag = CHN_united_front` | 抗日民族统一战线的现代版 |
| `CHN_nw_united_front_b` 统一战线（B：吞并） | 5 | 延安 | `create_wargoal` 对 CHI<br>`add_war_support = 0.1` | 先安内 |
| `CHN_nw_north_china` 东出华北 | 6 | 晋绥通道 + 统一战线 | `load_focus_tree = CHN_gaw`<br>`country_event = { id = CHN_start.7 }` | 出潼关，进华北，全树收束 |

> 敌人归属已核实（TNO 本体 `history/states`）：
> `QIN` 2427 酒泉 / 764 武威 / 604 海西 / 906 西宁 / 2429 果洛；`GAN` 1302 兰州 / 283 天水 / 2424 庆阳 / 2425 平凉 / 2426 银川 / 2423 武都；`SHX` 622 延安 / 2417 汾阳；`TIB` 601 玉树。

> 两个"二选一"用 `mutually_exclusive`，但**不要**让它们卡住主链——两条分支都指向同一个出口（`CHN_nw_north_china` 用 `prerequisite = { focus = A focus = B }` 的 OR 写法）。

---

## 3. 阶段三：`CHN_gaw`（大东亚战争）

### 3.1 结构

```
CHN_gaw_mobilize 总动员 (root)
├── CHN_gaw_guerrilla 敌后战场
│   └── CHN_gaw_hundred_regiments 百团大战
├── CHN_gaw_north_china 华北战役
│   └── CHN_gaw_manchuria 东北挺进
│       ├── CHN_gaw_korea 朝鲜问题
│       └── CHN_gaw_victory 光复
└── CHN_gaw_soviet_aid 苏援通道（条件：与 WRS 同阵营）
```

### 3.2 节点表

| 节点 | 成本 | 前置 | 效果 | 叙事 |
|---|---|---|---|---|
| `CHN_gaw_mobilize` 总动员 | 4 | 东出华北 | `add_war_support = 0.1`<br>`add_manpower = 5000`<br>`add_ideas = CHN_total_war` | 全国抗战的总开关 |
| `CHN_gaw_guerrilla` 敌后战场 | 4 | 总动员 | `add_ideas = CHN_guerrilla_warfare`（`army_org_factor`、`attrition` 类）<br>`add_equipment_to_stockpile` 轻武器 | 正面打不过就拖住 |
| `CHN_gaw_hundred_regiments` 百团大战 | 5 | 敌后战场 | `add_war_support = 0.05`<br>`army_experience = 50`<br>对日 `add_war_goal`/削弱 | 一次大规模破袭，打给世界看 |
| `CHN_gaw_north_china` 华北战役 | 5 | 总动员 | `create_wargoal` 对 MAN/JAP<br>`add_ideas = CHN_north_china_command` | 正面战场第一步 |
| `CHN_gaw_manchuria` 东北挺进 | 5 | 华北战役 | `create_wargoal` 对 MAN<br>`add_equipment_to_stockpile` 缴获式补给<br>`set_country_flag = CHN_manchuria` | 伪满的工业是最大的战利品 |
| `CHN_gaw_korea` 朝鲜问题 | 4 | 东北挺进 | 与 DPK 建交/驻军<br>`add_opinion_modifier`<br>可选：`create_wargoal` 对 JAP | 战后秩序的第一次表态 |
| `CHN_gaw_soviet_aid` 苏援通道 | 4 | 总动员 + `is_in_faction_with = WRS` | `add_dynamic_modifier` 苏援<br>`add_equipment_to_stockpile` 重装备 | 只有跟库兹涅佐夫站一起才有的选项 |
| `CHN_gaw_victory` 光复 | 6 | 东北挺进 | `country_event = { id = CHN_world.1 }`<br>`load_focus_tree = CHN_founding` | 触发 `SE_CHINESE_REUNIFICATION` 超级事件 |

---

## 4. 阶段四：`CHN_founding`（建国，0.4.0）

| 节点 | 成本 | 效果 | 说明 |
|---|---|---|---|
| `CHN_fd_land_reform` 土地改革 | 4 | `add_stability = 0.05`、`add_manpower = 5000` | 老区的老本行 |
| `CHN_fd_industry` 工业化 | 6 | GDP 增速 +3、全境 +2 建筑槽、`add_research_slot = 1` | 五年计划二期 |
| `CHN_fd_party` 党的建设 | 4 | `add_political_power = 100`、`add_ideas = CHN_party_state` | 一党制收尾 |
| `CHN_fd_succession` 接班 | 5 | **朱德去世** → `WRS_Mao_Anying` 回国接任（`promote_character`） | 与 `KUZ.superregional.7` 的回国事件对齐 |
| `CHN_fd_foreign` 外交定位 | 5 | 与 WRS 结盟 / 与 OFN 接触（二选一） | 三级冷战的站队 |
| `CHN_fd_constitution` 建国 | 6 | `set_cosmetic_tag = CHN_unitied`、结局画面 | 收尾 |

> 毛岸英回国后是 `CHN` 国籍（`KUZ.superregional.7` 里 `set_nationality = CHN`），但**没有被 CHN 招募**。接班节点里需要 `CHN = { recruit_character = WRS_Mao_Anying }` + `promote_character`，否则人物不在池子里。

---

## 5. 战争机制

**敌人顺序**（由近到远，符合"出疆"的地理逻辑）：

```
QIN（马家军：酒泉 / 武威 / 海西 / 西宁 / 果洛）
  → GAN（日本西北方面军：兰州 / 天水 / 庆阳 / 平凉 / 银川 / 武都）
  → SHX（阎系山西：延安 / 汾阳）
  → CHI（若走吞并线）
  → MAN（伪满）
  → JAP
```

**宣战载体**：国策只 `create_wargoal`，具体宣战交给决议（需要 `CHN_march_out` / `CHN_campaign_ready` 之类的 flag）。

**胜利判定**：`OTM_on_actions.txt` 里已经有一段：

```hoi4
if = {
    limit = {
        AND = {
            CHN = {has_war_with = JAP}
            CHI = {has_capitulated  = yes}
            MAN = {has_capitulated = yes }
        }
        CHN = {country_event = {id = CHN.gaw.1 days = 1}}#胜利
    }
}
```

**但 `CHN.gaw.1` 这个事件没有定义**（全仓搜只有这一处引用）。要么补事件，要么把这段改成发 `CHN_world.1`。

---

## 6. 必须先处理的四个坑

| # | 问题 | 影响 | 处理 |
|---|---|---|---|
| 1 | `CHN.gaw.1` 未定义 | 大东亚战争胜利后无事件，on_action 空转 | 补事件，或改用 `CHN_world.1` |
| 2 | `CHN.1` 一键吞并 11 个 tag | 与逐省推进路线冲突，误触发会直接跳过整条线 | 删掉或改成 `is_debug` 事件 |
| 3 | `CHN_start.1–10` 全是空壳 | 路线里每个节点都要挂事件，没内容 | 按节点逐个填 |
| 4 | `CHN_quanjiang_yitong` 没有 `load_focus_tree` | 统一后国策树直接断掉，玩家卡死 | 加 `load_focus_tree = CHN_northwest` |

---

## 7. 数值基线

| 项目 | 值 | 备注 |
|---|---|---|
| 阶段二总时长 | 约 2 年（12 节点 × 21–35 天） | 含战争时间 |
| 阶段三总时长 | 约 2–3 年 | 取决于对日战争 |
| 单节点战争支持 | +5%~10% | 全国动员前不要给太多 |
| 人力 | 单节点 2000–5000 | 陕北苏区可以给到 5000 |
| 工厂 | 阶段二 +3 左右 | 兰州是唯一例外 |
| 科研槽 | 阶段二不加，阶段四 +1 | 与阶段一合计 2 → 4 |

---

## 8. 实现顺序（MVP）

1. **补 `CHN.gaw.1`**（10 行事件，立刻消除空转）
2. **`CHN_quanjiang_yitong` 加 `load_focus_tree = CHN_northwest`**（否则后面全白搭）
3. **阶段二树架起来**（节点 + 效果，先不写事件）
4. **跑一遍**：出疆 → 河西 → 延安 → 东出华北，看节奏与数值
5. 再补阶段三、阶段四

---

## 9. 待定

1. **马家军 = `QIN`**（已确认）：占据 `2427 酒泉 / 764 武威 / 604 海西 / 906 西宁 / 2429 果洛`。**兰州（1302）、天水（283）不在它手里，而在 `GAN`（日本西北方面军）手里**；玉树（601）属 `TIB`；延安（622）属 `SHX`。所以"出疆"是**三段接力**：先打 QIN 拿走廊，再打 GAN 拿兰州·陇东，最后打 SHX 拿延安。
2. **CHI 的处置**：本仓已有 `CHN.5–11` 一整套"吞并 YUN/GUZ/MEN/GAN/SHX/CHI"的事件，看起来是旧的快速统一脚本。它们和策划里的"统一战线二选一"冲突，需要决定保留还是废弃。
3. **对日战争是否要等 GAW 超级事件**：如果日本在玩家动手前就被别人打崩，`CHN_gaw` 整棵树会失去意义，需要 `bypass` 或替代结局。
4. **朝鲜/越南**：0.3.0 做到"光复"即可，把朝鲜问题留成 0.4.0 的钩子。
