# 杭州市级公开统计数据整理与建模流程示例

## 项目简介

本项目用于展示城市层面公开统计数据的整理、清洗、指标标准化和基础建模流程。项目以杭州市 2016—2025 年市级指标整理思路为背景，公开仓库仅保留样例化数据与处理脚本，不包含区县面板数据、完整比赛论文或完整原始数据表。

项目重点不在于发布权威数据集，而在于记录一个完整的数据分析流程。因此该项目不对使用本数据包的用户所造成的风险与后果负任何责任：

- 指标口径整理
- 年度数据结构化
- 缺失值与非数值记录识别
- 指标标准化与综合指数构建
- 描述性统计与相关性分析
- 简化回归示例与 R² 解释

## 目录结构

```text
hangzhou-city-data-process-demo/
├─ README.md
├─ NOTICE.md
├─ requirements.txt
├─ data_sample/
│  ├─ city_level_indicators_sample.csv
│  └─ indicator_dictionary_sample.csv
├─ scripts/
│  ├─ 01_clean_city_indicators.py
│  ├─ 02_build_index_demo.py
│  ├─ 03_descriptive_statistics.py
│  └─ 04_regression_demo.py
├─ docs/
│  ├─ 指标体系说明.md
│  ├─ 数据处理流程.md
│  ├─ 数据来源说明.md
│  └─ 项目复盘.md
└─ results_sample/
```

## 数据范围说明

公开版仅保留市级样例数据，用于展示数据结构和处理流程。

- 数据层级：杭州市市级年度指标
- 时间范围：样例文件仅保留部分年份与部分指标
- 区县面板：不纳入公开仓库
- 原始材料：完整原始工作表与完整比赛材料不公开

## 使用方法

安装依赖：

```bash
pip install -r requirements.txt
```

按顺序运行：

```bash
python scripts/01_clean_city_indicators.py
python scripts/02_build_index_demo.py
python scripts/03_descriptive_statistics.py
python scripts/04_regression_demo.py
```

运行后将在 `results_sample/` 中生成清洗结果、指数示例、描述性统计和回归示例结果。

## 方法说明

本项目采用长表结构保存指标数据，字段包括指标分组、指标名称、单位、年份、数值和来源记录。脚本中示例性完成：

1. 将数值字段转为可计算格式；
2. 标记缺失、非数值和需要复核的记录；
3. 对部分正向指标进行极差标准化；
4. 计算示例性综合指数；
5. 使用最小二乘法计算简单回归系数与 R²。

## 重要说明

本仓库仅用于个人作品展示和流程记录。样例数据与中间结果不作为正式研究数据集，不建议在论文、报告或其他研究成果中直接引用。正式研究应以统计年鉴、统计公报和政府公开文件等原始来源为准。
