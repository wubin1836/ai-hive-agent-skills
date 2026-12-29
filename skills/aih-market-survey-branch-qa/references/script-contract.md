# 跳转结构校验

在本技能目录执行 `python3 -B scripts/validate_flow.py questionnaire.json`。Python 3 标准库，无网络、无写入。JSON 报告写到标准输出；退出码 0 仅代表结构通过，2 代表异常。

输入示例：

```json
{"start":"member","questions":[{"id":"member","next":["rating","END"]},{"id":"rating","next":["END"]}]}
```

`next` 是所有允许下一节点的显式集合，结束必须写 `END`；不解析条件字符串。题目 id 唯一，1–500 题，所有题从 start 可达，不允许环，即使环有退出分支也拒绝。问卷内容、选项对应、语义、必答兼容性以及线上渲染仍须人工/实际平台走查。输出不得包装成科学有效性或上线成功证明。

运行测试：`python3 -B -m unittest discover -s tests -v`。
