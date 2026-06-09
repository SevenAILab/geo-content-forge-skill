# 引擎路由：不同答案引擎奖励不同内容

GEO 最大的误区之一，是把所有平台都当成同一个搜索引擎。写作结构可以共享，但优先级必须按目标引擎调整。

---

## 一、先选主引擎

每次 brief 都要明确一个主目标：

```text
google-aio
chatgpt
perplexity
claude
deepseek
doubao
qwen
kimi
yuanbao
mixed
```

如果用户说“都要”，先选主要增长入口，再做兼容层。

---

## 二、引擎策略表

| 引擎 | 常见来源路径 | 主要抓手 |
|---|---|---|
| Google AI Overviews / AI Mode | Google 索引 + Gemini 综合 | 传统 SEO、可抓取、people-first 内容、E-E-A-T、权威来源、页面体验 |
| ChatGPT / SearchGPT | 搜索索引 + LLM 综合 | Bing/网页可索引、FAQ、实体清晰度、第三方权威提及、自然语言问答 |
| Perplexity | 实时网页检索 + 来源重排 | 新鲜度、权威域、直接答案、清晰来源、最近更新 |
| Claude web-enabled | 训练数据 + 检索 | 技术准确性、权威来源、实体识别、长文清晰度 |
| DeepSeek | 中文原生表达 + 逻辑链 | 结构化推理、中文语境、二三线/出海市场解释、事实链完整 |
| 豆包 | 简洁问答 | 短答案、FAQ、直接场景 |
| 千问 | 来源丰富长文 | 证据密度、长文结构、引用和表格 |
| Kimi | 长上下文与来源处理 | 长文、资料汇总、来源账本 |
| 元宝 | 腾讯生态与简洁问答 | 公众号/微信生态信号、FAQ、简洁结论 |

---

## 三、Google AIO 的特殊提醒

不要把 `llms.txt`、FAQ schema 或“AI 专用标签”包装成 Google AIO 的主要方法。Google 官方长期强调：面向 AI 搜索功能，站点应继续关注可抓取、可索引、结构清楚、对用户有帮助的内容和 Search Essentials。

实操重点：

- 保证页面能被 Googlebot 抓取和索引
- 标题、摘要和正文直接回答用户问题
- 展示经验、专业性、权威性、可信度
- 使用清晰来源、作者、更新时间
- 避免把 schema 写成正文没有的营销事实

FAQ 结构对可读性和其他答案引擎仍有价值，但不要承诺 Google 会展示 FAQ rich results。

---

## 四、llms.txt 与 Schema 的边界

### llms.txt

可以做：

- 帮助部分独立 AI 工具理解站点重点
- 给 ChatGPT/Perplexity/Claude 等非 Google 场景提供导航线索

不可以承诺：

- 保证被引用
- 保证进入 Google AI Overviews
- 替代站点质量、来源和权威性

### Schema / JSON-LD

只写正文中已经出现且有证据的事实。不要把价格、排名、效果、认证等营销信息偷偷塞进结构化数据。

---

## 五、中文平台适配

中文/出海项目要额外考虑：

- 知乎：解释型、经验型、问答型内容
- 小红书：真实场景、短问短答、案例感
- 公众号：体系化长文、品牌可信内容
- 百度百科/权威媒体：实体识别与信任信号
- 平台内搜索：标题和第一段的直答能力

不要伪造评价、问答或用户反馈。第三方 presence 要靠真实分发和真实内容积累。

---

## 六、市场优先级示例

| 市场 | 推荐优先级 |
|---|---|
| 中国大陆 | DeepSeek / 豆包 / 千问 / Kimi / 元宝 + 百度生态 |
| 美国/欧洲 | ChatGPT / Google AIO / Perplexity / Claude |
| 东南亚出海 | ChatGPT / Google AIO / DeepSeek / Perplexity，具体按行业和用户语言校准 |

这些只是默认假设。真实项目应根据流量来源、用户语言、竞品被引用情况和内容分发渠道调整。
