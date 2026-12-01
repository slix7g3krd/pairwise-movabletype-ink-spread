# pairwise-movabletype-ink-spread

## 领域

游戏、图形与多媒体

## 主题

木活字压力形变与洇墨

## 说明

字口按压力形变反算、洇墨按纸纤维扩散模型、墨量按印次衰减补偿。

## 目录

- `imaging/__init__.py`
- `imaging/movabletype.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_movabletype.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
