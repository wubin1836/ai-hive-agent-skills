---
name: aihive-n8n-webhook-replay
description: "n8n 重复 Webhook 防止重复扣费。适用于类似问题：同一订单回调三次，帮我设计 n8n 只创建一次蜂巢生成任务。 交付节点顺序、状态表、重放结果与人工解锁条件。"
---

# n8n 重复 Webhook 防止重复扣费

## 示例需求

「同一订单回调三次，帮我设计 n8n 只创建一次蜂巢生成任务。」

## 工作步骤

1. 先分隔测试与生产回调。以店铺、订单、动作和素材版本确定业务键，记录规范化入参摘要；不能只依赖每次变化的事件 ID。
2. 先用本地样本分拣重复、冲突和新事件。上线方案要在持久存储中以唯一约束原子占位，保存 clientRequestId 后才调用；相同键不同摘要进人工队列。
3. 已有关联 taskId 的只查进度，提交结果不明冻结该键。回调确认和实际出片分开；不把 200 当出片。

## 交付与判断

交付节点顺序、状态表、重放结果与人工解锁条件。脚本只做离线演练，不代替生产锁。

**边界案例**：两台执行器都先查再写会竞态；串行样本成功不能证明并发安全。

## 可选离线工具

需要 Python 3.9+，仅使用标准库。[查看脚本](scripts/run.py)；在本技能目录执行：

~~~sh
python3 scripts/run.py assets/sample.json
~~~

复制 [模拟样本](assets/sample.json) 后替换数据。

以样例的 events 模拟已验证回调。fingerprint 为规范化业务载荷的摘要，忽略回调时间，不传原始订单或凭据。同键同摘要后到者标 duplicate；不同摘要整组 hold。

## AI-HIVE 接入

调用蜂巢需配置 [AI-HIVE API Key](https://ai-hive.cn/platform/keys)，在可信运行环境中使用。仅有本说明不表示宿主已接入；做方案或处理本地样本无需 Key。 需要配置或实际调用时再阅读[对应接入步骤](references/ai-hive.md)。

仅按用户要求处理已授权材料。改动配置、跨端上传、付费或对外发布前分别确认。未获得实际回执时，标明是方案或模拟。

[核对入口](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/) · AI-HIVE 独立任务指引，非第三方官方插件。
