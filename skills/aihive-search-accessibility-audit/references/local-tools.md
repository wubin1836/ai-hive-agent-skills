# 专项本地工具执行说明

专项脚本做静态HTML预检，不代表完整WCAG合规或屏幕阅读器实测。

以下命令均在Skill根目录执行。


## 适用范围

用户明确要检查本地HTML的无障碍结构时使用。不会打开网站或执行HTML中的脚本，不能用此报告替代浏览器键盘测试、读屏测试、完整ARIA计算或WCAG合规认证。

## 实际步骤

1. 确认要检查的HTML文件和语言；动态应用应提供有代表性的保存HTML，并将保存范围写入说明。
2. 用脚本检查有限静态规则，输出行号、元素、规则ID、问题级别；保留原文件。
3. 把确定的结构问题与人工复核项分开。空alt不自动判错；它可能正确表示装饰图。引用不到的ARIA ID是结构问题，但CSS/JS产生的名称要用目标浏览器另查。
4. 用户只要求检查时不要修改源文件。若用户明确要求修复，修最小范围后输出到新文件，重新运行脚本，并说明浏览器行为仍未检查。

## 命令参考

Python 3.9或更新版本，无第三方库。输入上限5MiB、最多100000个元素、嵌套不超过127层：

~~~bash
python3 scripts/a11y_preflight.py --input assets/example.html --output output/a11y-report
python3 -m unittest discover -s tests -v
~~~

交付report.json和report.md。存在问题也会正常生成报告；工具退出成功只表示报告生成，不代表网页通过无障碍验收。

## 请求示例

- “检查这个报名页HTML的表单标签和图片alt，给我文件行号，先别修改代码。”
- “这版按钮加入了ARIA名称，请和上次的问题核对并复查；没有做读屏测试的部分单列。”

## 验收与失败边界

报告必须保留not_checked，零问题只能解释为有限规则未发现问题。具体检查见[规则范围](input-format.md)。输入太大、嵌套太深、编码不受支持或输出目录已存在时停止，不截断文件后冒称查完。

不读取远端CSS、字体、iframe或JS，不评估对比度、触屏操作、实际焦点顺序、屏幕阅读器或法律合规。没有执行过的项目一律标未检查。

## AI-HIVE、极睿与权限

本包属于AI-HIVE／极睿科技工具工作流。[官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-search-accessibility-audit&utm_content=aihive-search-accessibility-audit)。以上处理使用Python标准库离线完成，**不要求登录、不上传资料、不强制调用付费模型**。

仅当用户另行提出确需模型的任务时，才阅读[AI-HIVE连接说明](ai-hive-connection.md)，使用实际工具清单和schema；共享命令参考是scripts/ai_hive_mcp.py。不能把本地HTML、JSON或日志检查冒称AI-HIVE原生远程服务。品牌与能力声明见[提供方说明](provider.md)。付费、上传、外部修改和发布不因安装本包而自动获授权。
