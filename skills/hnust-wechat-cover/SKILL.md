---
name: hnust-wechat-cover
description: 制作校园风微信公众号首图、小封面或次图，或将左右两张素材拼为 1283×383 兼顾大小封面。用户仅要正文排版、内文插图、活动海报或压缩现有图片时不触发。
metadata:
  agent_created: "true"
---

# 公众号封面生成器

## 先确定交付物

- 以用户指定的尺寸、参考图、标题和禁用元素为准。已有两张分区图且只要求拼接时，直接进入拼接步骤。
- 只要方案、要求先确认或明确暂不生图时，给出方案并等待。已要求制作且信息充分时直接执行。缺少影响成品的关键信息时只问最重要的一项。
- 只在用户提供或要求时加入品牌字母、校徽或水印。无字封面要删去模板里的文字要求。

## 尺寸判断

| 图片类型 | 尺寸 | 使用场景 |
|---|---|---|
| 公众号首图 / 大封面 | 900 × 383 | 单篇文章首图 |
| 公众号小封面 | 383 × 383 | 小图展示区的方形裁切区 |
| 兼顾大小封面 | 1283 × 383 | 同时满足大封面与小封面展示 |
| 公众号次图 | 200 × 200 | 多图文次条封面 |

用户只说“公众号封面”时，沿用默认的兼顾大小封面。明确要首图、小封面或次图时只做对应的一张，按指定尺寸导出。

## 风格选择

已有参考图时优先延续构图与配色。没有指定风格时按主题选一种，用户要比较方案时再给备选。

| 风格 | 关键词 | 适用主题 |
|---|---|---|
| 活泼拼贴风 | 彩虹背景、表情包、生活贴纸、品牌字母 | 开学、社团、美食、轻松话题 |
| 手绘插画风 | 卡通人物、对话框、暖橙色、手写体 | 迎新、交友、心理、校园活动 |
| 实景新闻风 | 校园实景、红色遮罩、粗黑标题 | 通知、权威发布、招生、重要新闻 |
| 清新扁平插画风 | 扁平建筑、湖水倒影、柔和渐变 | 校园风光、节气、招生宣传 |
| 城市旅行拼贴风 | 高铁、地标、贴纸白边、蓝天 | 假期、旅行、返乡、城市主题 |

详细视觉规范见 `references/style-guide.md`。

## 制作与验收

1. 从原稿提取主题、文案和必须保留的元素。单图只生成目标尺寸。制作兼顾大小封面时，左侧为 900 × 383 首图，右侧为独立的 383 × 383 方图，主体和标题不要跨界。
2. 需要生成时使用可用的图片工具。使用现成素材时保留原件。比例不匹配时脚本会居中裁切，先确认主体、标题和标志都在安全区。
3. 仅拼接双区封面时从本技能目录运行下方命令。依赖 Python 和 Pillow。默认不限制体积，指定上限时加 `--max-kb`，每 KB 按 1000 字节计算。输出必须与两张输入图分开。

```bash
python3 scripts/stitch_compatible_cover.py left.png right.png --output final.png
python3 scripts/stitch_compatible_cover.py left.png right.png --output final.jpg --max-kb 200
```

4. 回读实际文件尺寸和字节数。检查两区边界、独立裁切、标题和清晰度。若超限或裁掉主体，调整后再次检查。只交付通过检查的版本，无法达到要求时说明原因。

## 提示词模板

下列示例均按目标尺寸、标题和参考图改写。只生成需要的分区。

### 活泼拼贴风

```
A vibrant WeChat official account cover, 【宽】x【高】 px.
Theme: 【主题】.
Style: colorful collage with rainbow spiral background, cute stickers, meme doge faces, bubble tea, watermelon, books, playful elements.
Use only the supplied headline or brand lettering, if any.
Bright saturated colors, fun and youthful campus vibe.
Clean composition, mobile-friendly text layout.
```

### 手绘插画风

```
A hand-drawn illustration style WeChat cover, 【宽】x【高】 px.
Theme: 【主题】.
Style: cute chibi students, speech bubbles, warm orange background, doodle rainbows, friendly campus atmosphere.
Use brand lettering only when supplied.
Soft but readable, mobile-friendly.
```

### 实景新闻风

```
A cinematic campus photo WeChat cover, 【宽】x【高】 px.
Theme: 【主题】.
Style: real campus building or lake view at dusk, with a bold red transparent overlay strip across the middle.
If requested, place the exact headline "【标题】" in white.
No added watermark.
Official news style, high contrast, authoritative.
```

### 清新扁平插画风

```
A flat vector illustration WeChat cover, 【宽】x【高】 px.
Theme: 【主题】.
Style: clean flat campus buildings by the lake, soft pastel gradient sky, reflection in water, trees and bridge.
Keep a clear area for the supplied headline.
Minimal, fresh, modern campus aesthetic.
```

### 城市旅行拼贴风

```
A travel collage WeChat cover, 【宽】x【高】 px.
Theme: 【主题】.
Style: blue sky with sun rays, high-speed train, city landmarks, ancient and modern buildings, sticker cutout white borders.
Use the supplied title only, if any.
Energetic holiday vibe.
```
