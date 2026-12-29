# 数据分析与本地统计

## 先取得有范围的样本

先由用户确定平台、日期、类目、关键词、账号类型及读取预算。保存本次实际JSON响应，不把公开预览当成完整检索。网页人工记录与REST原始字段分开，缺值用null。

feed至少保留id、platform、likes、comments、shares、publishedAt、observedAt及url。creators至少保留id、platform、followers、followers_at、video_count、high_count和profile_url。字段名以实际返回为准；若需要映射，记录映射表，不凭猜测对齐。把原始响应保存为sample.json，脚本只读此文件：

```sh
python3 scripts/analyze_sample.py sample.json --kind video
python3 scripts/analyze_sample.py creators.json --kind creators
```

此助手不访问网络、不读取Key、不上传数据、不修改输入。它按平台+ID去重（同ID多快照保留输入首条并报告重复数），分平台计算中位数/极值/有效n/缺失率。缺平台或ID保留且标记无法完整去重。0是有效数值，null/布尔/负值/非数值不是有效互动。没有author_id时不以作者名字合并计算集中度。

千赞作品占比仅在video_count>0、0<=high_count<=video_count时计算，分母是已收录作品，不是账号全部作品。followers快照过期判断需另按用户时效要求处理，脚本不推断。

## 人工/Agent分析层

1. 商品相关性清洗先于统计；记录保留、排除与无法判断，不只挑支持结论的样本。
2. 主题、使用场景、受众和商品用途是分析编码，不伪装成平台原生字段。只在原文/视频可见范围内编码；看不到视频就不写画面结论。
3. 比例注明分子分母与未知项；中位数注明有效n；不同平台、时间窗、作者样本不混排。
4. 若要跨期比较，需要同口径两份真实快照；单期样本只建立基线。无销量/曝光不算转化、ROI或市场份额。
5. API hasMore=false也只表明该查询分页结束，不证明全网完整。每页预算内数据应写“已读取样本”，不是行业总量。

## 交付表头

数据范围、读取时间、查询条件、实际记录数、去重后数量、指标有效n、缺失率、来源链接、事实发现、分析推断、数据缺口、下一步验证。

## 研究数据处理

不要把账号资料或原始样本默认上传到第三方。报告使用公开业务字段；排除私人联系方式、密钥和用户未授权信息。新建本地文件时不覆盖用户原有快照。
