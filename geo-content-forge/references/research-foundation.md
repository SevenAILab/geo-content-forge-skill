# 研究依据：把论文和平台规则变成可执行约束

本 Skill 的方法不是 SEO 玄学，而是把研究、平台文档和内容实践转成可执行规则。引用这些来源时，要以最新公开资料为准。

---

## 方法来源映射

| 来源 | 关键发现 | Skill 中的约束 |
|---|---|---|
| GEO: Generative Engine Optimization, arXiv:2311.09735 | 引用、统计、来源和流畅度能提升生成式引擎可见度；关键词堆砌效果差 | Princeton 四动作、禁止关键词堆砌 |
| Lost in the Middle, arXiv:2307.03172 | 长上下文中模型对开头和结尾更敏感，中间信息容易被忽略 | 开头放独立摘要，FAQ 和来源放结尾，关键条件不要只出现在中段 |
| FActScore, arXiv:2305.14251 | 长文本事实应拆成原子事实逐条核验 | atomic fact card |
| Self-RAG, arXiv:2310.11511 | 生成过程应包含自我批判和检索决策 | Phase 4 证据自审 |
| ALCE, arXiv:2305.14627 | 引文质量可以衡量，答案应被来源支持 | sources.json 与承重事实来源绑定 |
| RAG, arXiv:2005.11401 | 检索增强能降低幻觉 | M0-M3 数据模式和证据账本 |
| STORM, arXiv:2402.14207 | 先大纲和多视角规划，再写长文，质量更稳定 | Phase 2 蓝图与 query fan-out |
| Google Search Central | AI 搜索仍依赖可抓取、可索引、有帮助的内容与 Search Essentials | Google 路由不迷信 `llms.txt` 和特殊 schema |
| Schema.org | 结构化数据有助机器理解 | JSON-LD 只能写正文已有且有证据的事实 |

---

## 使用原则

- 论文结论是强 prior，不是永恒真理。
- 平台行为会变，涉及“最新规则”时应查官方文档。
- 不要把实验提升百分比写成对客户的确定承诺。
- 方法要落到可执行检查：脚本、模板、sources.json、quality-report.json。

---

## 需要定期复核的项目

```text
Google 对 FAQ rich results 和 AI search guidance 的最新说明
ChatGPT / Perplexity / Claude 的来源和引用策略变化
中文平台对外链、公众号、小红书、知乎内容的引用倾向
GEO 论文后续复现或反驳研究
AutoGEO 等自动优化方法对各引擎偏好漂移的观察
```
