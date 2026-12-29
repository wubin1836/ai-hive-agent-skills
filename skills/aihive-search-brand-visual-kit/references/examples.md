# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做公司统一视觉，按我提供的材料输出能直接使用的结果。

实际执行：先固定Logo、字体和色板，再产出多类物料，交付可复用规范及每种尺寸的样稿。 优先读取Logo及源稿色值、字体，固化规则并渲染海报局部与封面样例。

验收：规范有明确参数和资产清单，待确认项单列，样例能按规则复做。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.png" --output "output/check-1.json"
```

## 场景2

用户请求：给品牌定一套蓝白配色和信息卡样式，Logo不改。

实际执行：保留原Logo，在用户认可的色彩方向内定义色值、层级和留白并制作真实卡片源稿。

验收：Logo未变，配色和版式可执行，卡片可编辑且渲染一致。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.png" --output "output/check-2.json"
```

