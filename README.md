# 华为 WATCH FIT 全系列自制 & 复刻表盘合集

> **⚠️ 重要系统限制提示**  
> 本仓库 `.hwt` 表盘的侧载安装目前**仅支持【安卓（Android）】及【鸿蒙 4.3 及以下】系统的手机**。  
> 暂不支持 iOS / 苹果手机，以及鸿蒙 5.0 / HarmonyOS NEXT 及以上系统。

本仓库长期维护并同步 **华为 WATCH FIT 2 / FIT 3 / FIT 4、WATCH GT 系列圆表（GT 3/4/5/6）及 WATCH 5 / WATCH 6** 自制与经典复刻表盘，当前共收录 **23 款造型设计 · 134 个独立 `.hwt` 表盘文件**（全部包含 AOD 息屏常亮），并提供完整安装教程与后续更新同步。

- **作者**：wueiiang（[@wuweixiang178-rgb](https://github.com/wuweixiang178-rgb)）
- **适配规格**：
  - `HUAWEI WATCH FIT 3 / FIT 4`：`408×480` / `HWHD13` / `2.x.z`（文件名含 `_Fit3.hwt`）
  - `HUAWEI WATCH FIT 2`：`336×480` / `HWHD11` / `2.1.1`（文件名含 `_Fit2.hwt`）
  - `HUAWEI WATCH GT 系列圆表（GT 3 / 4 / 5 / 6 · 46mm 等 466 圆形款）`：`466×466` / `HWHD09` / `2.4.1 & 2.8.1`（二进制 v2，文件名含 `_GT.hwt`）
  - `HUAWEI WATCH 5 / WATCH 6（全智能 1.y.z 系列）`：`466×466` / `HWHD09` / `1.4.1`（XML+PNG 原生架构，文件名含 `_Watch5.hwt`）
- **国内高速镜像（夸克网盘）**：[点击打开夸克网盘合集](https://pan.quark.cn/s/3ec5711fcf93)（`https://pan.quark.cn/s/3ec5711fcf93`）

---

## 一、安装教程（推荐使用腕连手表助手）

### 方式一：使用「腕连手表助手」安装（推荐，无需电脑）

- **腕连社区官网**：https://ws.fseatech.cn
- **手机应用 APK 下载页**：https://ws.fseatech.cn/apk-resources

1. **下载工具**：用安卓 / 鸿蒙 4.3 及以下手机访问上方腕连社区官网或 APK 下载页，下载安装最新版「腕连手表助手」。
2. **下载表盘 `.hwt`**：从本仓库 `watchfaces/` 目录（或上方夸克网盘）下载对应你手表机型的 `.hwt` 文件到手机本地：
   - **FIT 3 / FIT 4** → 选 `_Fit3.hwt`（408×480 / `HWHD13`）
   - **FIT 2** → 选 `_Fit2.hwt`（336×480 / `HWHD11`）
   - **GT 系列圆表（GT 3 / 4 / 5 / 6）** → 选 `GT_Series/` 下的 `_GT.hwt`（466×466 / `HWHD09` / `2.x.z`）
   - **WATCH 5 / WATCH 6** → 选 `Watch5_Watch6/` 下的 `_Watch5.hwt`（466×466 / `HWHD09` / `1.4.1`）
   - *切勿跨机型或跨系统架构混装（GT 系列的 `2.x.z` 与 WATCH 5/6 的 `1.4.1` 不可互装）。*
3. **连接手表**：打开「腕连手表助手」，授予蓝牙、位置与存储权限，保持手机蓝牙开启并与手表完成连接。
4. **本地导入安装**：在助手内选择本地导入 / 安装表盘，选中刚下载的 `.hwt` 文件推送至手表并等待进度完成。
5. **表端验证**：推送完成后在手表上切换至新表盘，检查亮屏、AOD 息屏、扫秒/跳秒动效及长按自定义功能是否正常。

### 方式二：使用 Gadgetbridge 等开源工具侧载（进阶备选）

Android 端亦可使用支持华为穿戴协议的开源工具（如 Gadgetbridge）导入 `.hwt` 表盘推送至手表；部分固件版本需先完成密钥配对，普通用户优先推荐使用方式一。

> 完整文字版说明见根目录 [使用与安装说明_华为Fit系列全系表盘_by_wueiiang.txt](./使用与安装说明_华为Fit系列全系表盘_by_wueiiang.txt)。

---

## 二、重磅推荐：09｜胖胖数字扫秒（BubbleSweep · 原生 6Hz 扫秒）

<p align="center">
  <img src="./previews/09_封面_横版4比3_胖胖数字扫秒表盘.png" width="72%" alt="华为 Fit 系列 胖胖数字扫秒表盘">
</p>

- **目录**：
  - Fit 3/4：[`watchfaces/09_胖胖数字扫秒_BubbleSweep/Fit3_Fit4/`](./watchfaces/09_胖胖数字扫秒_BubbleSweep/Fit3_Fit4/)
  - GT 系列圆表：[`watchfaces/09_胖胖数字扫秒_BubbleSweep/GT_Series/`](./watchfaces/09_胖胖数字扫秒_BubbleSweep/GT_Series/)
  - WATCH 5 / WATCH 6：[`watchfaces/09_胖胖数字扫秒_BubbleSweep/Watch5_Watch6/`](./watchfaces/09_胖胖数字扫秒_BubbleSweep/Watch5_Watch6/)
- **核心亮点**：
  - **Fit 3 / Fit 4 & GT 圆表原生 6Hz 扫秒秒针**（Watch 5/6 采用 1.4.1 原生秒针兼容架构）：叠加柔和拖尾羽化实现更顺滑的连续走针观感；
  - **实时当前小时高亮**：12 个满屏贴边珍珠白胖胖立体数字（圆表版采用 1:1 纯正圆排布），当前整点小时自动点亮珊瑚红（24 小时制自动映射到 1~12 位置）；
  - **居中迷你数字时钟 + 低功耗 AOD**：表盘正中叠加小号 `HH:MM` 数字时间，息屏常亮功耗控制在安全阈值内（圆表版仅 8.03%）；
  - **四角弧形控件长按自定义**：步数 / 温度天气 / AQI / 电量 / 压力 5 选 1，全贴合屏幕弧边排布。
- **双版本说明**：
  - `BubbleSweep_ExactCurved_*.hwt`：**精确贴边弯弧版**（1% 精准弯弧电量 + 1°C 精准弯弧温度，推荐优先体验）
  - `BubbleSweep_Safe_*.hwt`：**高兼容稳妥版**（固件白名单精简帧，如个别固件版本出现兼容回退可切换此版）

---

## 三、全套表盘分类目录（共 134 个 `.hwt`）

| 分类目录 | 包含款式与特色 | FIT 3/4 | FIT 2 | GT 圆表 | Watch 5/6 | 小计 |
| --- | --- | :---: | :---: | :---: | :---: | :---: |
| [`01_Nothing风格表盘合集_5款`](./watchfaces/01_Nothing风格表盘合集_5款/) | NothingSolaris / Matrix / Dial / Mono（4 色）+ MegaDot 辉光大字点阵（3 色），已全面原生适配 466×466 圆表 | 19 | 7 | 19 | 19 | **64** |
| [`02_全屏竖纹极简_ScanTall`](./watchfaces/02_全屏竖纹极简_ScanTall/) | 顺应表镜圆角变形、6px 光学光栅竖纹、1Hz 中轴微缝（冰青蓝 / 银白 / 落日炽焰） | 3 | 3 | — | — | **6** |
| [`03_苹果流体双色_FluxSplit`](./watchfaces/03_苹果流体双色_FluxSplit/) | 对标 watchOS 11 Flux，SF Pro Rounded Heavy 撞色大字 + 1Hz 中轴脉冲（烈焰橙 / 钛银 / 深海青） | 3 | 3 | — | — | **6** |
| [`04_苹果Ultra模块化_UltraModular`](./watchfaces/04_苹果Ultra模块化_UltraModular/) | 左右 24 格贴边刻度条、中置心率+秒数卡、底部 3 枚可自定义同心圆环（高能橙 / 钛银白 / 夜红） | 3 | 3 | — | — | **6** |
| [`05_竞速斜体运动_NikeCompact`](./watchfaces/05_竞速斜体运动_NikeCompact/) | 粗斜体竞速时间、右上角实时秒数动效卡、底部 3 枚可自定义运动胶囊（荧光黄 / 极简白 / 绯红青） | 3 | 3 | — | — | **6** |
| [`06_全能快捷六圆钮_AppDock`](./watchfaces/06_全能快捷六圆钮_AppDock/) | 曲面电量/步数刻度 + 6 枚玻璃圆钮（均支持长按自定义 12 项控件与原生 APP） | 3 | 3 | — | — | **6** |
| [`09_胖胖数字扫秒_BubbleSweep`](./watchfaces/09_胖胖数字扫秒_BubbleSweep/) | **原生 6Hz 扫秒**、实时小时珊瑚红高亮、居中迷你时钟、四角贴边长按自定义（ExactCurved / Safe 双版），含圆表原生适配 | 2 | — | 2 | 2 | **6** |
| [`10_经典复刻合集_8款26包`](./watchfaces/10_经典复刻合集_8款26包/) | AuraGlow / BentoTick / BubbleRing / ChronoEdge(3色) / SheepDepth 景深双羊 / PopMonsters / Fit5Terrain(2色) / Fit5Orbit(3色) | 13 | 13 | — | — | **26** |
| [`11_战术罗盘扫秒_TacticalDial`](./watchfaces/11_战术罗盘扫秒_TacticalDial/) | **黑白双配色 + 原生 6Hz 扫秒**、微网格战术表盘、360° 罗盘刻度、7 日中文星期高亮弧、三凹面仪表子盘（步数/海拔/温度） | 2 | — | — | — | **2** |
| [`12_红粉潮酷叠字_KineticDuo`](./watchfaces/12_红粉潮酷叠字_KineticDuo/) | 超大歪斜强重叠叠字 + 4 套配色（红粉原版 / 赛博青绿 / 落日橙金 / 电光紫蓝）+ 纯黑 OLED 环绕式分段刻度条 | 4 | — | — | — | **4** |
| [`13_佳明点阵战术_TacticalLCD`](./watchfaces/13_佳明点阵战术_TacticalLCD/) | 佳明 MIP 点阵战术液晶风、荧光绿表圈定位标、冰蓝点阵大字时间、像素心率 ECG、抖动波形趋势图与全维遥测 | 1 | — | — | — | **1** |
| [`14_苹果液态玻璃_LiquidGlass`](./watchfaces/14_苹果液态玻璃_LiquidGlass/) | **光学液态玻璃特效**（SDF 曲面折射 + 色散微晕 + 双极菲涅尔镜面高光）、玫瑰丝绒渐变底、通透三环活动胶囊与三枚液态玻璃圆形组件 | 1 | — | — | — | **1** |
| **合计** | **23 款造型设计** | **57** | **35** | **21** | **21** | **134** |

---

## 四、实机宣传海报预览

<table>
  <tr>
    <td align="center"><img src="./previews/01_海报_Nothing风格5款合集.png" width="260"><br><b>01 Nothing 风格 5 款合集</b></td>
    <td align="center"><img src="./previews/02_海报_全屏竖纹_ScanTall.png" width="260"><br><b>02 全屏竖纹 ScanTall</b></td>
    <td align="center"><img src="./previews/03_海报_流体双色_FluxSplit.png" width="260"><br><b>03 流体双色 FluxSplit</b></td>
  </tr>
  <tr>
    <td align="center"><img src="./previews/04_海报_Ultra模块_UltraModular.png" width="260"><br><b>04 Ultra 模块化 UltraModular</b></td>
    <td align="center"><img src="./previews/05_海报_竞速斜体_NikeCompact.png" width="260"><br><b>05 竞速斜体 NikeCompact</b></td>
    <td align="center"><img src="./previews/06_海报_全能快捷_AppDock.png" width="260"><br><b>06 全能快捷 AppDock</b></td>
  </tr>
</table>

<p align="center">
  <img src="./previews/01_预览_Nothing风格圆表GT_Watch5_4款.png" width="96%" alt="Nothing 风格圆表版 4 款预览（GT 系列 / Watch 5 / Watch 6 · 466×466）">
</p>

<p align="center">
  <img src="./previews/01_预览_MegaDot辉光点阵圆表GT_Watch5_3色.png" width="88%" alt="MegaDot 辉光大字点阵圆表版 3 色预览（GT 系列 / Watch 5 / Watch 6 · 466×466）">
</p>

<p align="center">
  <img src="./previews/09_预览_胖胖数字扫秒圆表GT_Watch5.png" width="64%" alt="胖胖数字扫秒圆表版预览（GT 系列 / Watch 5 / Watch 6 · 466×466）">
</p>

<p align="center">
  <img src="./previews/11_预览总览_四款精选复刻5版.png" width="96%" alt="11~14 四款精选复刻（战术罗盘黑白6Hz扫秒 / 歪斜叠字 / 佳明点阵战术 / 苹果液态玻璃）">
</p>

<p align="center">
  <img src="./previews/12_预览总览_歪斜叠字四色合集.png" width="94%" alt="12 KineticDuo 潮酷歪斜叠字四色合集">
</p>

<p align="center">
  <img src="./previews/10_预览总览_经典复刻8款.png" width="90%" alt="10 经典复刻 8 款预览总览">
</p>

---

## 五、后续更新与一键同步（维护说明）

本仓库内置自动化同步脚本 [`scripts/sync_watchfaces.py`](./scripts/sync_watchfaces.py)。本地开发工作区有新表盘或文档更新时，只需执行：

```powershell
python scripts/sync_watchfaces.py --push -m "feat: 新增/更新表盘"
```

即可自动校验并同步最新 `.hwt` 文件、海报与安装说明并推送到 GitHub。
