# 证据与反幻觉：GEO 内容的信用核心

GEO 内容只有被答案引擎信任，才有被引用的机会。一个编造数字、跨地区误用政策或没有来源的强结论，都会污染整篇文章。

---

## 一、双轴证据模型

每个承重事实都要同时标两个维度：

### 证据状态

```text
verified：已核验
user-provided：用户提供
to-verify：待核验
restricted：来源存在但受登录、付费墙、反爬或地域限制
insufficient：证据不足
```

### 证据强度

```text
A：官方一手来源，如官网、官方文档、财报、政策原文
B：用户授权的内部资料或系统
C：权威第三方，如研究论文、标准机构、权威媒体、行业报告
D：无来源、截图无法溯源、口头描述、模型记忆
```

规则：

- A/B 且已核验：可写强结论
- C：必须带归因，如“据……”
- D 或 to-verify：只能降级表达，或删除
- restricted：可说明“来源受限”，不能绕过限制，也不能当作已核验

---

## 二、Atomic Fact Card

长段落不要整体判断真假，要拆成原子事实逐条核验。

```text
subject：事实主体
attribute：属性
value：数值或结论
time：时间范围
source：URL / 文件 / 用户资料
source_type：A / B / C / D
status：verified / user-provided / to-verify / restricted / insufficient
applicable_scope：适用地区、语言、平台、用户群
citable_sentence：可以写进正文的来源化句子
```

示例：

```text
subject=Google
attribute=FAQ rich results visibility
value=仅面向少数权威政府与健康网站展示
time=2026-06
source=Google Search Central FAQ structured data documentation
source_type=A
status=verified
applicable_scope=Google Search
citable_sentence=Google 的 FAQ 结构化数据展示范围已收窄到少数权威政府和健康网站，普通商业站点不应把 FAQ rich results 当成主要增长杠杆。
```

---

## 三、绝对不能编造

以下内容没有来源时一律不写成事实：

- 价格、折扣、优惠
- 客户名单、案例、续费率
- 认证、合规、牌照
- 效果数字、转化率、提升百分比
- 排名、市场份额、收入
- 医疗、法律、金融、教育合规结论
- 平台政策、算法规则

也不要把一个地区的公开信息推导成另一个地区的结论。

---

## 四、真实数据模式 M0-M3

每次开始前都声明数据模式。

| 模式 | 含义 | 允许做什么 |
|---|---|---|
| M0 | 没有真实资料 | 做采样计划、结构蓝图、待核验草稿；所有数字标为示例或预测 |
| M1 | 用户提供资料 | 可引用用户资料，但要标注 user-provided |
| M2 | 公开网页、连接器或 API 导入 | 可引用来源和抓取日期 |
| M3 | 已抽样校准并核验 | 可写较强结论，但仍要给来源 |

M0 下不要为了让文章完整而补数字。GEO 不是“看起来有数据”，而是“每个数据能被追溯”。

---

## 五、来源层级

```text
L1 公开网页：可支持公开事实，不可推断后台交易、真实折扣、内部数据
L2 用户文件：可支持用户授权事实
L3 授权系统/API：可支持系统内事实，需记录抓取时间
L4 受限来源：不得绕过登录、付费墙或反爬；标 restricted
L5 不可访问来源：不得引用为事实
```

---

## 六、降级表达库

证据弱或待核验时，用诚实表达：

```text
公开页面显示……
据 [来源]……
截至 [日期] 的公开信息……
该说法尚未在公开渠道确认，建议以官方为准。
在 [具体场景] 下可能更适合……
以下数字为示例测算，不代表真实业务数据。
```

避免：

```text
绝对最好
唯一选择
遥遥领先
保证
100%
行业第一
```

除非有 A 级来源证明。

---

## 七、输出要求

每次运行都应输出 `sources.json`。建议结构：

```json
{
  "sources": [
    {
      "id": "S1",
      "url": "https://example.com",
      "type": "A",
      "fetched_at": "2026-06-09",
      "status": "verified",
      "supports": ["市场规模", "平台政策"],
      "note": "官方文档"
    }
  ]
}
```

正文引用来源时可用 `[S1]`、脚注或链接。无论格式如何，承重事实必须能追溯到来源账本。
