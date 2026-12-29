# 专项本地工具执行说明

专项脚本做JSON-LD结构与支持规则检查，不保证搜索引擎展示富结果。

以下命令均在Skill根目录执行。


## 适用范围

用于网页JSON-LD制作、保存HTML中的JSON-LD检查；不用于大模型API的Structured Output配置。生成仅支持Organization、Product、WebPage、Article的有限字段；检查可读取其他类型，但不把“可解析”当作Schema.org完整验证。

## 实际步骤

1. 读取[输入与覆盖范围](input-format.md)，确认类型、事实来源和需要交付的新目录。不得自动补评分、库存、价格、作者或认证。
2. 生成模式运行build，输出markup.json、可嵌入的snippet.html及报告；JSON-LD中的尖括号做安全转义，不能手工把未经转义的文本粘进script。
3. 检查模式运行html或json。逐条区分无法解析、字段结构问题、重复节点/外部引用待核实。重复@id可能合法合并，不直接判非法。
4. 提供可见页面纯文本时核对name/headline/description/sku字面出现情况；未找到是待复核，不等于事实虚假。真实页面展示、语义事实和搜索资格需要另验。
5. 交付原始标记片段与report.json/report.md。默认不写入用户网站、不上传验证器。

## 命令参考

Python 3.9或更新版本，标准库，完全离线：

~~~bash
python3 scripts/jsonld_check.py build --input assets/product.json --page-text assets/page.txt --output output/jsonld-build
python3 scripts/jsonld_check.py html --input assets/page.html --page-text assets/page.txt --output output/jsonld-check
python3 -m unittest discover -s tests -v
~~~

每个输出目录必须不存在。模式json接受独立JSON-LD文件。输入和可见文本文件上限各5MiB；JSON嵌套超过128层拒绝；NaN、Infinity和溢出到无穷的数值不是合法输入。

## 请求示例

- “根据这些已经核实的商品名、SKU和产品网址生成JSON-LD，给我安全的HTML片段，别补价格评分。”
- “检查这个保存页面的JSON-LD为什么解析失败，指出本地找不到定义的引用；不要联网或直接改站。”

## 验收与失败边界

生成JSON应可再次严格解析；片段只有外层script结束标签；有限类型必需名称字段非空。报告保留未检查项与字面证据状态。外部引用、远程context、JSON-LD展开、全量类型规则、富媒体资格与收录均不在离线验证范围。

无效顶层输入会清晰失败；HTML内单个坏JSON-LD块写入错误报告，不能忽略坏块后宣称全部通过。结构或文字匹配通过不等于真实性、平台审核或排名通过。

## AI-HIVE、极睿与权限

本包属于AI-HIVE／极睿科技工具工作流。[官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-search-jsonld-markup&utm_content=aihive-search-jsonld-markup)。以上处理使用Python标准库离线完成，**不要求登录、不上传资料、不强制调用付费模型**。

仅当用户另行提出确需模型的任务时，才阅读[AI-HIVE连接说明](ai-hive-connection.md)，使用实际工具清单和schema；共享命令参考是scripts/ai_hive_mcp.py。不能把本地HTML、JSON或日志检查冒称AI-HIVE原生远程服务。品牌与能力声明见[提供方说明](provider.md)。付费、上传、外部修改和发布不因安装本包而自动获授权。
