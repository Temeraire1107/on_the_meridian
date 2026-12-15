# CHN 科技树 · 第一版实现说明

> 对象：`common/technologies/OTM_CHN_tech.txt`、`common/units/equipment/OTM_CHN_equipment.txt`
> 配套：`docs/OTM_CHN_focus_design.md`（国策）、`docs/OTM_CHN_post_unification_design.md`（出疆与建国）
> 时间窗：1962–1970（与 `CHN_focus_tree` 的阶段一/二对齐）

---

## 0. 设计定位

CHN 在 1962 年只有 **2 个科研槽**、起始科技停在 1945–1950 水平。所以这条线不追求"全套科技树"，而是**用 12 项科技补上"边区能自己造什么"**：

- **不新开分栏**：全部插进 TNO 现有分栏（工业 / 步兵 / 炮兵 / 电子 / 空军）的底部空档。
- **装备单独命名**：不沿用 TNO 的 "Advanced Infantry Rifle" 之类通用名，而是定义 5 件中国制式装备（56式、54式、58式、歼-6）。
- **只对 CHN 开放**：每项科技都有 `allow = { original_tag = CHN }`，其他国家在树里看不到可研究状态。
- **年份 + 前置**：`start_year` 控制时代，跨文件前置用 `allow` 里的 `has_tech`，CHN 内部用 `path` 串线。

---

## 1. 科技清单（12 项）

| # | 科技 ID | 名称 | 年份 | 分栏 / 坐标 | 前置 | 效果 |
|---|---|---|---|---|---|---|
| 1 | `CHN_self_reliance` | 自力更生 | 1962 | industry (0,20) | — | 工厂上限效率 +5%、效率增长 +5%、换线损失 +5% |
| 2 | `CHN_third_front` | 三线建设 | 1965 | industry (2,20) | 自力更生 | 建造速度 +10%、建筑槽 +10% |
| 3 | `CHN_daqing_oil` | 大庆油田 | 1966 | industry (0,22) | 自力更生 | 石油产出 +10%、本地资源 +5%、工厂产出 +3% |
| 4 | `CHN_peoples_industry` | 社队工业 | 1968 | industry (2,22) | 三线建设 | 起始效率 +5%、上限效率 +3%、消费品生产 -5% |
| 5 | `CHN_lop_nur` | 罗布泊工程 | 1970 | industry (0,24) | 晶体管 | 核反应堆建造 +15%、导弹发射井 +10%、科研 +2% |
| 6 | `CHN_transistor` | 晶体管化 | 1966 | electronics (0,28) | — | 科研速度 +3%、加密 +5%、解密 +5% |
| 7 | `CHN_type56_rifle` | 56式枪族 | 1962 | infantry (0,54) | `infantry_weapons_3` | 解锁 **56式半自动步枪** |
| 8 | `CHN_type54_howitzer` | 54式榴弹炮 | 1963 | artillery (0,36) | `artillery_1950` | 解锁 **54式122mm榴弹炮** |
| 9 | `CHN_type56_rpg` | 56式火箭筒 | 1964 | infantry (2,54) | 56式枪族 + `infantry_at` | 解锁 **56式40mm火箭筒** |
| 10 | `CHN_type58_aa` | 58式高射机枪 | 1964 | artillery (2,36) | `antiair_1950` | 解锁 **58式14.5mm高射机枪** |
| 11 | `CHN_peoples_war` | 人民战争 | 1963 | infantry (4,54) | — | 组织度 +5%、士气 +5%、补员率 +5%、补给消耗 -3% |
| 12 | `CHN_j6_fighter` | 歼-6 | 1964 | air (0,4) | `fighter_1950` | 解锁 **歼-6** |

> 分栏坐标都放在现有科技的最大 y 之下（industry 最大 18、electronics 26、infantry 52、artillery 34、air 2），因此不会与 TNO 本体科技撞格。

---

## 2. 装备清单（5 件）

全部继承 TNO 同代装备的 `archetype` 与 `picture`，只覆盖数值与名字；**不新增美术资源**。

| 装备 ID | 名称 | 原型 | 基准 | 关键数值 |
|---|---|---|---|---|
| `CHN_infantry_equipment_56` | 56式半自动步枪 | `infantry_equipment` | `infantry_equipment_2` (1958) | 防御 38 / 软攻 17 / 穿透 12 / 0.5 IC |
| `CHN_artillery_equipment_54` | 54式122mm榴弹炮 | `artillery_equipment` | `artillery_equipment_2` | 软攻 36 / 硬攻 30 / 3.75 IC |
| `CHN_anti_tank_equipment_56` | 56式40mm火箭筒 | `anti_tank_equipment` | `anti_tank_equipment_1` (1958) | 硬攻 33 / 穿甲 70 / 1.3 IC |
| `CHN_anti_air_equipment_58` | 58式14.5mm高射机枪 | `anti_air_equipment` | `anti_air_equipment_2` | 对空 32 / 硬攻 32 / 4 IC |
| `CHN_fighter_equipment_j6` | 歼-6 | `fighter_equipment` | `jet_fighter_equipment_1` (1950) | 速度 1150 / 机动 90 / 对空 45 / 42 IC |

> 定位是"比 TNO 同代通用装备略差、但便宜且能自产"，避免 CHN 靠科技线反超工业国。

---

## 3. 文件清单

| 文件 | 作用 |
|---|---|
| `common/technologies/OTM_CHN_tech.txt` | 12 项科技定义 |
| `common/units/equipment/OTM_CHN_equipment.txt` | 5 件 CHN 装备 |
| `interface/OTM_CHN_technologies.gfx` | 科技图标别名（`GFX_<id>_medium`，指向现成 dds） |
| `localisation/simp_chinese/OTM_CHN_tech_l_simp_chinese.yml` | 简中科技名/描述 + 装备名/描述 |
| `localisation/english/OTM_CHN_tech_l_english.yml` | 英文对照 |

本地化文件按仓库惯例保存为 **UTF-8-BOM**。

---

## 4. 已验证 / 待实测

已做的静态校验：

- 所有 `has_tech` 前置（`infantry_weapons_3`、`infantry_at`、`artillery_1950`、`antiair_1950`、`fighter_1950`）在 TNO 本体存在；
- 所有 `parent`（`infantry_equipment_2` 等）在 TNO 本体存在；
- 所有 category 都在 `technology_tags/00_technology.txt` 的 `technology_categories` 里；
- 12 个 `GFX_<id>_medium` 与 12 项科技、全部 loc 键（含 `_desc`）一一对应；
- 括号配平、无重复 ID。

进游戏时需要确认（我这边无法启动游戏）：

1. `error.log` 里没有 `OTM_CHN_tech` / `OTM_CHN_equipment` 的解析错误；
2. 科技树对应分栏底部能看到 12 个新格，图标正常，且只有 CHN 能点；
3. 研究 56式/54式/58式/歼-6 后，生产界面出现对应装备，名字与 `_short` 正常；
4. 数值手感：2 个科研槽在 1962–1970 内能否点完 12 项（大概率点不完，属于预期）。

## 5. 后续可做

1. **数值调平**：按实机节奏决定 `research_cost`（现在 1.5–2.5）与修正幅度。
2. **与国策咬合**：把 `CHN_lop_nur`、`CHN_third_front` 改成需要国策 flag（`CHN_campaign_ready`、`CHN_soviet_aid_unlocked`），与 `docs/OTM_CHN_focus_design.md` 的苏援线接上。
3. **坦克/装甲**：TNO 的坦克是 chassis + 变体体系，CHN 的 59 式适合走 `create_equipment_variant`（参照 `CHN - P.R.China.txt` 里 T-54/T-44 的写法），不适合直接加 equipment 条目。
4. **专属美术**：把 `interface/OTM_CHN_technologies.gfx` 里的 `texturefile` 换成自制图标即可，无需改科技定义。
5. **海军/支援连**：留给 0.4.0。
