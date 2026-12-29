# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做推广链接加来源标记，按我提供的材料输出能直接使用的结果。

实际执行：使用确认的UTM命名规则批量生成链接，检查已有参数及编码；该步骤不提供统计平台。 读取CSV与命名字典，运行参数生成，抽样解码核对，列出冲突行。

验收：原目标语义保留，成功/失败逐行对应，没有打开或发放链接。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.html" --output "output/check-1.json"
```

## 场景2

用户请求：旧utm_source要改成公众号，其余参数别动。

实际执行：记录明确替换授权，仅替换输入指定UTM字段，另存结果并检查未指定重复参数。

验收：替换范围可核对，不擅自改其他活动值，不声称得到流量统计。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.html" --output "output/check-2.json"
```

