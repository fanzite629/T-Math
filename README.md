# T-Math

数学建模课程作业的协作模板：Astra（本地）拆题，Gemini（本地）先审方向、后验结果、最后撰写，Claude（云端）实现与测试，项目负责人批准方案与合并。

## 从哪里开始

1. 先读 [AGENTS.md](AGENTS.md) 和 [协作流程](docs/WORKFLOW.md)。每家 AI 开工时在任务里指定角色和当前阶段；这个仓库不会自动呼叫各家 AI。
2. 按 [材料清单](inputs/README.md) 准备题目、评分要求、数据字典和数据。只在有授权时把原题或数据纳入仓库或交给云端；公开仓库中默认仅放合成示例和通用模板。
3. 用 [交接模板](handoffs/TEMPLATE.md) 记录输入版本、交付件、证据、阻断项和下一步。各任务各分支、各 PR，负责人核对后合并。
4. 先跑下面的合成示例，确认 Python 和运行路径。它不是实际作业模型。

## 本地冒烟测试

需要 Python 3.10+，只用标准库。在仓库根目录执行：

```bash
python src/smoke.py --input data/example/synthetic.csv --output outputs/smoke.json
python -m unittest discover -s tests -v
```

Windows 上若使用 Python Launcher，把 `python` 换成 `py -3`。示例预期：3 行，均值 4.0，最小 2.0，最大 6.0。

## 目录

- `inputs/`：题面、评分要求、数据字典的准备说明
- `data/example/`：仅供验证环境的合成数据；真实原始数据默认放在被忽略的 `data/raw/`
- `docs/`：流程、方案和审查规则
- `handoffs/`：阶段交接
- `src/`、`tests/`：跑数入口、自动测试
- `outputs/`：本地运行输出，默认不跟踪
- `reports/`：只基于核验结果写报告
