# Codex Skills

公众号正文排版和校园封面制作。每个技能都能单独安装。

| 技能 | 适用任务 | 内置资源 |
|---|---|---|
| [rainbow-wechat-format](skills/rainbow-wechat-format) | 把 Markdown 或粘贴的正文排成彩虹风 HTML | 可复用的彩虹模板与移动端样式 |
| [hnust-wechat-cover](skills/hnust-wechat-cover) | 制作首图、小封面、次图或兼顾大小封面 | 五种构图风格和双区拼接脚本 |

## 正文效果示例

[彩虹版](examples/zuel-baoyan-rainbow.html) · [奶油杏仁学术风](examples/zuel-baoyan-warm.html) · [小清新绿版](examples/zuel-baoyan-green.html) · [可爱便签版](examples/zuel-baoyan-cute.html) · [小熊清新黄蓝风](examples/zuel-baoyan-bear.html)

这些是整篇静态样稿，供浏览器预览。单独安装正文技能时只带彩虹风的可复用模板。

## 安装

在新目录中克隆仓库，按需复制整个技能子目录。同名技能已存在时先比较版本，避免覆盖个人修改。

```bash
git clone https://github.com/bingzhenxigua1-ai/rainbow-wechat-format.git
cd rainbow-wechat-format
mkdir -p "$HOME/.codex/skills"
cp -R -n skills/rainbow-wechat-format "$HOME/.codex/skills/"
cp -R -n skills/hnust-wechat-cover "$HOME/.codex/skills/"
```

需要拼接封面时，使用安装有 Pillow 9.1 或更新版本的 Python 3.9+ 环境。正文模板可以单独使用。

## 验证

在仓库根目录运行以下命令。测试使用临时素材，不需要公众号账号。

```bash
python3 -m unittest discover -s tests -v
```

## 添加新技能

在 `skills/` 下新建与技能同名的目录，写入 `SKILL.md`，将运行所需资源放在该目录内，再更新上方索引。

## License

MIT
