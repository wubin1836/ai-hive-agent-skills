# 输入与覆盖范围

build输入对象：type和facts。facts所有值必须是非空字符串。

| type | 有限支持字段 |
|---|---|
| Organization | name（必需）、description、url、logo |
| Product | name（必需）、description、url、sku |
| WebPage | name（必需）、description、url |
| Article | headline（必需）、description、url、datePublished、dateModified |

URL只接受无用户名密码的HTTP(S)绝对地址；日期只接受YYYY-MM-DD。未知字段拒绝，不自动推断嵌套Offer、Review、作者或商业数据。生成标记固定使用https://schema.org上下文，但不会请求它。

html模式解析application/ld+json块；json模式接受独立对象、数组或含@graph的对象。检查节点形状、@type形状、@id形状/重复定义/未解析引用，以及url/logo基本URL格式。嵌套属性的完整合法性不在覆盖范围；非对象数组值不会被误判为节点。

--page-text必须是用户确认的可见纯文本，不要传原始HTML。证据检查仅检查有限文本字段字面值。无page-text则not_checked，找不到则not_found，找到则literal_match；匹配不代表事实已独立验证。
