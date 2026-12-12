# algorhythm

Classic algorithms with step-by-step ASCII visualisation — zero dependencies.

## 用途

学算法时最痛苦的是「知道代码在跑，但不知道每一步发生了什么」。algorhythm 用一个统一的 `Snapshot`（当前数组/DP 表/图 + 高亮哪些元素正在比较）+ `Visualiser`（把快照渲染成 ASCII 柱状图、表格、图邻接表）解决这件事：每个算法都提供 `*Steps()` 生成器和 `*()` 纯函数两个版本，既能看动画，又能拿结果。

## 覆盖的算法

| 类别 | 算法 | 时间复杂度 |
|------|------|-----------|
| 排序 | 冒泡 / 选择 / 插入 / 归并 / 快排 / 堆排 | O(n²) ~ O(n log n) |
| 查找 | 线性 / 二分 | O(n) / O(log n) |
| 图 | BFS / DFS / Dijkstra / 拓扑排序 | O(V+E) / O((V+E)log V) |
| 动态规划 | 斐波那契 / 编辑距离 / 01 背包 / LCS | O(n) ~ O(m·n) |

## 示例

```python
from algorhythm import bubble_sort_steps, Visualiser, complexity

for frame in Visualiser(max_frames=5).play(bubble_sort_steps([5, 2, 9, 1])):
    print(frame)
    print()

print(complexity("quicksort"))  # ('O(n log n) avg, O(n^2) worst', 'O(log n)', 'unstable')
```

输出片段：
```
--- compare 0,1 ---
  0 @ @@@@ 5
  1 @ @@@ 2
  2 = ======= 9
  3 = @ 1
```

## 架构

- **算法层** — 每个算法有纯函数版（返回最终结果）和生成器版（yield `Snapshot`）
- **数据层** — `Snapshot` 描述一步：数组/表格/图 + 高亮角色（active/sorted/pivot）
- **视图层** — `Visualiser` 把快照渲染成 ASCII，支持柱状图、DP 表、邻接表
- **元数据** — `complexity(name)` 返回（时间, 空间, 稳定性）

## 测试

```bash
python -m unittest discover -s tests -v   # 22 tests
```

MIT License.
