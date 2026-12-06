# 雪王鼠标指针主题（SnowKing Cursors）

一套以蜜雪冰城「雪王」卡通表情为主题的 Windows 鼠标指针，覆盖全套 **17 种系统状态**。

![预览](总览.png)

## 系统要求

- Windows 10 / Windows 11（`.cur` 光标格式）
- 不支持 macOS、Linux

## 安装

### 方式一：一键脚本（推荐）

1. 下载本仓库 ZIP 并解压，或 `git clone` 到本地。
2. 保持 `.cur` 光标文件与 `install.cmd` 在同一目录，不要单独挪动里面的光标文件。
3. 双击 `install.cmd`；若被安全提示拦截，右键 → **以管理员身份运行**。
4. 看到 `Installed cursor scheme: SnowKingCursors (17 states)` 即安装成功。
5. 若桌面光标没有立刻变化：注销重新登录，或在任务管理器中重启「Windows 资源管理器」。

### 方式二：手动逐个指定

1. 打开 **设置 → 蓝牙和设备 → 鼠标 → 鼠标指针**（或控制面板 → 鼠标 → 指针）。
2. 在「自定义」列表中逐个选中状态，点「浏览」指向仓库根目录下对应的 `.cur`：

| 系统状态 | 光标文件 |
|---|---|
| 正常选择 | `normal_select.cur` |
| 帮助选择 | `help_select.cur` |
| 后台运行 | `working_in_background.cur` |
| 等待（忙碌） | `busy.cur` |
| 精确选择 | `precision_select.cur` |
| 文本选择 | `text_select.cur` |
| 手写 | `handwriting.cur` |
| 不可用 | `unavailable.cur` |
| 垂直调整 | `vertical_resize.cur` |
| 水平调整 | `horizontal_resize.cur` |
| 沿对角线缩放（↘↖） | `diagonal_resize_nwse.cur` |
| 沿对角线缩放（↙↗） | `diagonal_resize_nesw.cur` |
| 移动 | `move.cur` |
| 候选选择 | `alternate_select.cur` |
| 链接选择 | `link_select.cur` |
| 位置选择 | `location_select.cur` |
| 个人选择 | `person_select.cur` |

3. 另存为方案后应用、确定。

## 还原默认指针

双击 `restore.cmd`，即可恢复 Windows 自带的 Aero 默认指针。

## 调整指针大小

**设置 → 辅助功能 → 鼠标指针 → 拖动「大小」滑块**。本包只替换图案，不固定大小。

## 目录结构

```
snowking-cursors/
├ install.cmd / install-cursors.ps1   安装脚本
├ restore.cmd / restore-cursors.ps1  还原脚本
├ *.cur                               17 个 .cur 光标（根目录）
├ manifest.json                       主题元数据与 17 状态清单
├ 状态映射表.csv                       人读状态对照表
├ 总览.png                            全套光标预览大图
├ cursor_assets/masters/              各状态母图 PNG
└ generators/                         生成光标所用的 Python 脚本（参考）
```

## 自定义与重新生成

`generators/` 目录下是合成位图、打包 `.cur`、切割抠图所用的 Python 脚本（依赖 Pillow、NumPy），**仅用于作者重新生成光标，与日常安装使用无关**。普通使用者无需打开或修改这些脚本；只有你打算二次自制、重新打包光标时，才需要把脚本内写死的作者本机绝对路径改成你自己的目录。

## 版权说明

雪王形象及相关元素版权归 **蜜雪冰城** 所有。本仓库仅用于个人桌面美化与学习交流，**请勿用于商业用途**；如涉及官方合作或授权，请联系版权方。
