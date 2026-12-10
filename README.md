# 最后的避难所 · 汉化改版
### The Last Shelter — Chinese Remaster (Fan-made)

> 原版：*The Last Shelter* © 2012 Toffee Games / Not Doppler
> 本仓库是对原版 Flash 游戏的逆向改版，仅用于学习与交流，非商业用途。

---

## 这是什么

这是 2012 年 Flash 塔防游戏 **The Last Shelter**（4399 译名《外星蠕虫入侵》，亦译《最后的避难所》）的改版：

- 从 Armor Games 提取原版 SWF（7.0 MB，`the-last-shelter-13199.swf`）；
- 直接修改 SWF 字节码与资源，不重写游戏；
- 修复原版最影响手感的设计，补全汉化，并加入战场图鉴；
- 用 [Ruffle](https://ruffle.rs/) 在浏览器中运行，无需安装 Flash。

**在线游玩：** https://yunxizheng.github.io/the-last-shelter-cn/

---

## 预览

![主菜单](docs/menu.png)

![战斗画面](docs/gameplay.png)

![战场图鉴 · 防御工事](docs/codex-turrets.png)

![关卡地图与图鉴入口](docs/map.png)

![战场图鉴 · 外星蠕虫](docs/codex-enemies.png)

---

## 三项主要改动

### 1. 炮台独立索敌（原版雷达半圆限制）

原版里所有炮台共享基地雷达的扫描方向：`WeaponBehaviour.IsTargetVisible()` 会把炮台到敌人的向量与“波次方向”（`WorldQuery.GetWaveDirectionAtPoint`）做点积，只有位于雷达朝向半圆内的敌人才会被攻击，雷达背面的炮台即使敌人进入射程也不会开火。

改版在 AVM2 字节码层把该判定中的比较常量从 `0` 改为 `-1`：

```text
Utils.Dot(delta, waveDirection) >= 0   →   Utils.Dot(delta, waveDirection) >= -1
```

单位向量点积恒 ≥ -1，因此判定恒成立。炮台仍保留射程、视线遮挡与转向逻辑，只是不再受雷达方向约束。基地雷达的动画保留为装饰，不再影响战斗。

> 补丁位置：`patch/IsTargetVisible.pcode`（方法体 1137），由 `src/build.py` 写入。

### 2. 完整汉化

- 提取并翻译了 SWF 内全部 **206 条** `DefineEditText` 文本（主菜单、教程、建造/升级面板、提示、结算、制作人员等）；
- 将 5 个内嵌字体替换为按用字裁剪的 **思源/微软雅黑** 子集（`fonts/cjk-bold.ttf` / `cjk-regular.ttf`），保证中文正常渲染且体积可控；
- 文本以 UTF-8 写回 SWF，排版沿用原版的字号、颜色与对齐。

翻译表：`data/translation.json`；生成脚本：`src/build_translation.py`。

### 3. 战场图鉴

关卡地图底部的「更多游戏」是一个指向 Not Doppler 的外链，离线改版中已无意义，因此把它替换为 **「图鉴」**，与「主菜单 / 研究」并列放在原版底部按钮栏中（不额外占用界面）。点击后打开图鉴浮层，包含三个页签：

- **防御工事**：速射机枪 / 重型火炮 / 火箭炮 / 能量采集器，可切换 Lv.1–Lv.3，查看生命、攻击力、攻击间隔、射程、DPS、造价、升级造价与解锁关卡；
- **外星蠕虫**：8 种敌人的生命、速度、攻击力、攻击间隔、理论 DPS 与威胁度；
- **改版说明**：本次三项改动的说明与数值口径。

图鉴入口沿用原版按钮栏与美术：深蓝金属面板、金色描边、六边形纹理。数据直接取自游戏内实体模板与 `UpgradeData`，未改动平衡性。打开图鉴时通过 Ruffle API 暂停游戏，关闭后恢复；`C` 键也可随时开关。

---

## 如何运行

### 在线

打开 GitHub Pages 即可。首次加载需要数秒（Ruffle 的 WASM 约 10 MB）。

### 本地

页面通过 `fetch`/XHR 加载 SWF，**不能直接双击 `index.html`**（`file://` 会被 CORS 拦截）。在仓库根目录执行：

```bash
cd web
python -m http.server 8765
# 浏览器访问 http://127.0.0.1:8765/
```

或把 `web/` 整个目录部署到任意静态服务器（需正确返回 `application/wasm`）。

### 单独运行 SWF

`web/game.swf` 也可用支持 AS3 的 Flash 播放器 / Ruffle 桌面版直接打开。存档保存在播放器的本地共享对象中。

---

## 目录结构

```text
web/                    可部署的静态站点
  index.html            游戏页 + 图鉴
  style.css             界面样式（对齐原版美术）
  app.js                Ruffle 启动、图鉴渲染、页签/快捷键
  game.swf              改版后的 SWF（汉化 + 索敌补丁）
  data/codex.js         图鉴数据（由 codex.json 生成）
  assets/units/*.png    4× 导出的炮台/敌人图标
  vendor/               Ruffle 0.8.0 web-selfhosted
data/
  templates.xml         从 SWF 提取的实体模板
  translation.json      206 条中英对照
patch/
  IsTargetVisible.pcode 单方法 P-code 补丁
src/                    提取、构建、校验脚本
docs/                   截图
```

## 重新构建

需要 JDK 17+、Python 3.10+、[JPEXS FFDec](https://github.com/jindrapetrik/jpexs-decompiler)：

```bash
# 1. 下载原版 SWF 到 src/original.swf
node src/fetch2.js

# 2. 生成字体子集与翻译文本
python src/build_fonts.py
python src/build_translation.py

# 3. 打补丁 + 换字体 + 写入译文
python src/build.py          # 输出 build/game_cn.swf

# 4. 部署到 web/
cp build/game_cn.swf web/game.swf
```

`src/build.py` 中的 `1137` 是 `WeaponBehaviour.IsTargetVisible` 的 method body 索引，可用 `-config showMethodBodyId=1` 重新确认。

---

## 技术说明

- **工具链**：FFDec 26.6.0（P-code 导出/汇编、字体/文本替换）、Python + fontTools（字体子集）、Pillow（图标裁切）、Ruffle 0.8.0（运行时）。
- **字节码补丁**：没有重写被混淆的 `WeaponBehaviour` 类，只导出单方法 P-code 并改一个常量，再按 method body 索引汇编回去，最大限度避免破坏原逻辑。
- **字体**：按全部译文用字生成 451 字形子集，替换 SWF 内 5 个字体标签，文本 tags 不变。
- **图鉴**：纯 HTML/CSS/JS，叠加在 Ruffle 画布下方；打开时通过 Ruffle API `suspend()` 暂停游戏，关闭时 `resume()`。
- **为什么不用原版启动器**：原 SWF 依赖 Flash 插件与 Armor Games 站点资源，Ruffle 直接跑 SWF 更可靠。

## 已知问题

- 基地雷达仍保持旋转动画（已无功能作用），未改动该 MovieClip；
- 原版部分动态拼接字符串（如 `Mission `、`XP`）仍为英文缩写，属于代码常量而非文本字段；
- Ruffle 对极少数 AS3 特性的兼容性可能随版本变化，建议使用最新 Chrome/Edge/Firefox；
- 游戏平衡、关卡数据、存档格式均未改动。

## 版权与致谢

- 游戏原作：**Toffee Games**，发行：**Not Doppler** / Armor Games；
- 本仓库仅包含用于兼容与汉化的修改，不主张对原作美术、音效、关卡数据的版权；
- 感谢 [Ruffle](https://ruffle.rs/) 让 Flash 游戏得以继续运行，感谢 [JPEXS FFDec](https://github.com/jindrapetrik/jpexs-decompiler) 提供的反编译与汇编能力。

如版权方认为本项目不妥，请联系删除。
