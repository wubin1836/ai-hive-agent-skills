# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做本地文件内容搜索，按我提供的材料输出能直接使用的结果。

实际执行：仅索引指定目录中的受支持文本文件，保留路径和段落来源，新增变更可增量更新。 在目录外新建 SQLite，用 build 建库，读状态后 query 指定短语并核对原行。

验收：只有授权目录内容入库，结果有来源，不支持文件明确跳过。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：资料改过了，更新索引并查交付周期。

实际执行：用相同 root 执行 update，再 query '交付周期'，检查变更和删除索引记录。

验收：变化反映到新索引，源文件未被删改，命中具有当前索引时哈希。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

