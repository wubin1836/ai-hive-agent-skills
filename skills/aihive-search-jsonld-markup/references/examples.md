# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做结构化信息标记，按我提供的材料输出能直接使用的结果。

实际执行：从网页真实内容构造适用JSON-LD并校验，不能标网页不存在的评价或保证富结果展示。 选择支持的Product字段，建立事实输入并生成JSON和转义HTML片段，核对可见文本。

验收：字段与资料一致，片段可解析且安全，未生成不存在的商业数据。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.html" --output "output/check-1.json"
```

## 场景2

用户请求：这份保存页面里的JSON-LD报错，帮我定位问题。

实际执行：逐块严格解析，检查节点形状、ID及引用，将坏块与外部待核验引用分别列出。

验收：错误可定位，坏块未被静默忽略，未声称搜索展示已通过。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.html" --output "output/check-2.json"
```

