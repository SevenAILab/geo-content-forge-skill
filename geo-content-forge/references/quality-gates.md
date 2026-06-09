# 质量门：把“高质量”变成可检查结果

`geo-content-forge` 的交付边界是质量门。文章没有通过硬门槛，就不能称为最终稿。

---

## 一、硬门槛

任一失败，`quality-report.json` 必须输出 `next_action: 需修复`。

### 结构

- 只有一个 H1
- 至少一个 H2
- 开头有 context-free summary
- 中文摘要 80-120 字符，英文摘要 40-60 词
- 每个主要 H2 下方有可独立摘取的答案块
- FAQ 至少 3 个问题
- 正文先行，分析表和备注放附录

### Princeton 四动作

- 至少 1 条直接引用
- 至少 3 个具体统计或数字
- 承重事实有来源
- 文章通过反 AI 味检查

### 证据

- `sources.json` 存在且格式合法
- 数字、价格、排名、案例、证书、效果不能无来源
- 数据模式 M0-M3 已声明
- M0 下不得把示例数字写成真实数据
- 受限来源标为 `restricted`，不绕过访问限制

### 反 AI 味

- 禁用开头为 0
- 禁用空话为 0
- 无来源超级词为 0
- 每段有具体性锚点

### 品牌纪律

- 品牌提及次数不超过 brief 上限
- 不把品牌自述写成第三方事实
- 不把品牌 CTA 塞满全文

---

## 二、软提醒

软提醒不一定阻断交付，但能修就修：

- 来源数少于 8
- 没有更新时间
- 该有对比表时没有表格
- 段落太长
- 作者、资质或编辑说明缺失
- 内链/外链不足

---

## 三、推荐建议的可证伪规则

任何 GEO 建议都要能被验证，不要写“多发优质内容”这种空话。建议应包含四部分：

```text
观察：为什么这件事可能有效？
依赖：它依赖什么条件？
失败自检：怎么知道它没起作用？
领先指标：早期看什么指标？
```

示例：

```text
建议：把 FAQ section 放在正文后 70% 位置。
观察：答案引擎和读者都容易提取短问短答。
依赖：FAQ 必须来自真实 query fan-out，不是编造问题。
失败自检：发布后 30 天，目标问题没有在站内搜索、Perplexity 引用或 ChatGPT 搜索结果中出现。
领先指标：FAQ 页面被抓取、目标 H2 进入 Search Console 查询、第三方工具显示片段引用增加。
```

---

## 四、quality-report.json 结构

```json
{
  "skill": "geo-content-forge",
  "file": "draft.md",
  "target_engine": "chatgpt",
  "data_mode": "M1",
  "sources_json": "sources.json",
  "checks": [
    {
      "name": "context_free_summary_len",
      "passed": true,
      "value": 96,
      "expect": "80-120",
      "level": "hard"
    }
  ],
  "open_questions": [],
  "next_action": "可交付"
}
```

脚本只能检查一部分问题。无法被脚本证明的证据判断，要在人工审校中补充说明。
