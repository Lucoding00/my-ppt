# 装饰件素材（来自公司胶片 pptx）

本目录保存从 `iMasterCloud DME IQ技术主打胶片 _ 客户版 _ (1).pptx` 提取的原始矢量图元。
运行时不需要读取这些文件——同样的图形已以 data URI 内嵌进 `assets/components-v2.css`
的 deco 段，页面只写类名。这里保留原文件，便于回溯、替换与二次提取。

## 图标 `icons/`

| 文件 | CSS 类 | 内容 | 来源 |
|---|---|---|---|
| `realtime.svg` | `ppt-icon--realtime` | 时钟 + 闪电（实时感知） | slide 6 / media `image35.svg` |
| `resource.svg` | `ppt-icon--resource` | 立方体组（资源 / 对象） | slide 6 / media `image37.svg` |
| `device.svg` | `ppt-icon--device` | 设备柜（设备 / 服务器） | slide 9 / media `image58.svg` |
| `tune.svg` | `ppt-icon--tune` | 滑块（调优 / 配置） | slide 9 / media `image60.svg` |
| `analysis.svg` | `ppt-icon--analysis` | 饼图（分析 / 诊断） | slide 9 / media `image62.svg` |
| `monitor.svg` | `ppt-icon--monitor` | 显示器趋势（监控 / 看板） | slide 9 / media `image64.svg` |
| `scan.svg` | `ppt-icon--scan` | 扫描框（巡检 / 发现） | slide 9 / media `image66.svg` |

文件保持 PPTX 内原样（含 Office 生成的 `<style>` 类名）。CSS 用 `mask-image` 引用它们，
因此页面可以通过 `--icon-color` 改色，而不受原始 `#666666` / `#A3A3A3` / `#E0E0E0` 限制。

## 遮罩、折角与地板

运行时由 CSS 直接绘制（`ppt-mask` / `ppt-fold`），不需要读取文件。这里额外保留了三份参考 SVG，
方便在其它工具里复用或核对：

| 文件 | 对应组件 | 内容 | 来源 |
|---|---|---|---|
| `mask-down.svg` | `ppt-mask`（默认方向） | 白 → 透明 的纵向渐隐层 | slide 3 / 9 / 14 的 `gradFill` + `alpha` |
| `fold-tr.svg` | `ppt-fold`（默认右上） | 17×17 渐变灰直角三角形 | slide 12 / 14 案例卡折角 |
| `fold-bl.svg` | `ppt-fold--bl`（左下） | 17×17 镜像折角 | slide 12 / 14 案例卡折角 |
| `floor.svg` | `ppt-tray--floor` | 255.56×18.46 灰色双层地板（外层更宽更靠下，内层压在上面） | slide 3 / `组合 39` |

原始参数（供核对）：

- 图片渐隐：`gradFill` angle 270°，`#FFFFFF` opacity 1 → `#666666` opacity 0.95/0.96。
- 折角：`rightTriangle` 17×17pt，`#8E8C8B` → `#333333`；CSS 版本统一到 7 色板（`#C2C2C2 → #666666`）。

## 原稿截图 `source/`

`source/*.png` 是从幻灯片截图里裁出的取证图（图标列、虚线圆环、遮罩、折角、托板、步骤链），
用于解释「这个装饰件从原稿哪里来」。对照页：`out/deco-source.html`。

## 重新提取的方法

1. 用 PowerPoint COM 导出页面截图：`win32com.client.Dispatch("PowerPoint.Application")`。
2. 解包 pptx：`unzip` 后看 `ppt/media/` 与 `ppt/slides/slideN.xml`。
3. 原生 SVG 直接复制到 `icons/`；渐变遮罩读 `slideN.xml` 里的 `a:gradFill` / `a:gsLst`。
4. 新图标要同步三处：本目录、`components-v2.css` 的 `--icon-svg`、`prompt-v2.md` §4.6.1。
