# GEO Content Forge Skill

面向 AI 搜索和生成式答案引擎的内容锻造 Skill。它把 GEO/AEO 写作从“泛泛 SEO 文章”推进到“有证据、可抽取、可引用、可质量门检查”的交付流程。

## 开源地址

https://github.com/SevenAILab/geo-content-forge-skill

## 一句话安装

```bash
npx skills add https://github.com/SevenAILab/geo-content-forge-skill --skill geo-content-forge
```

如果要全局安装到支持的 Agent：

```bash
npx -y skills add https://github.com/SevenAILab/geo-content-forge-skill -g --all
```

## 它解决什么问题

很多 GEO 内容只是在文章里堆关键词、FAQ 和“AI 搜索”字样，但缺少真实来源、答案块、引擎路由和质量门。

`geo-content-forge` 会强制执行：

- 先声明数据模式 M0-M3，不编造事实
- 先做 query fan-out 和问题式 H2，再写正文
- 每个 H2 有可独立摘取的答案块
- 承重事实进入 `sources.json`
- 用 Princeton GEO 四动作：引用、统计、来源、流畅度
- 按 ChatGPT、Perplexity、Google AIO、Claude、中文 AI 平台做路由
- 通过 `quality-report.json` 判断是否可交付

## 适用场景

- GEO / AEO / AI 搜索优化文章
- FAQ hub、对比页、榜单、解释型内容、品牌知识页
- 旧文重写，让内容更容易被 AI 引用
- 出海品牌的可引用内容体系
- GEO 内容质量审校和证据审计

## 文件结构

```text
.
├── README.md
└── geo-content-forge
    ├── SKILL.md
    ├── agents
    │   └── openai.yaml
    ├── evals
    │   └── evals.json
    ├── references
    │   ├── anti-ai-slop.md
    │   ├── citability-and-structure.md
    │   ├── engine-routing.md
    │   ├── evidence-and-facts.md
    │   ├── gotchas-and-evals.md
    │   ├── princeton-9-methods.md
    │   ├── quality-gates.md
    │   ├── research-foundation.md
    │   └── templates.md
    └── scripts
        ├── audit_sources.py
        └── quality_check.py
```

## 验证命令

```bash
python3 /Users/seven/.codex/skills/.system/skill-creator/scripts/quick_validate.py geo-content-forge
python3 -m py_compile geo-content-forge/scripts/quality_check.py geo-content-forge/scripts/audit_sources.py
```

检查成稿：

```bash
python3 geo-content-forge/scripts/quality_check.py draft.md --brand "品牌名" --brand-limit 8 --lang cn --engine chatgpt --data-mode M1 --sources-json sources.json
```

## 作者

Seven AI Lab

如需在线一键体检，可使用配套网站 [BrandGEO (brandgeo.app)](https://brandgeo.app/en/tools/geo-audit) 免费检测 AI 搜索可见度与 GEO 结构。
