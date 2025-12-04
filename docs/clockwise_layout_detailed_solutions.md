# 思维导图顺时针布局详细方案

## 需求分析

### 目标布局
- **第一个分支**：右侧最上方（Y值最大）
- **顺时针方向**：右侧从上到下（Y值递减），然后左侧从下到上（Y值递增）
- **最后一个分支**：左侧最上方（Y值最大）

### 当前布局问题
- 右侧分支：从上到下 ✓（符合要求）
- 左侧分支：从上到下 ✗（需要改为从下到上）

---

## 方案一：修改子节点堆叠顺序

### 核心思路
**不改变分支列表顺序，只改变左侧子节点的Y坐标计算方式，让它们从下到上排列。**

### 实现原理

#### 1. 修改 `_stack_children_vertically` 函数

**当前逻辑（第585-671行）：**
```python
def _stack_children_vertically(self, branches: List[Dict], column_x: float, side: str) -> Dict:
    positions = {}
    current_y = 0  # 从Y=0开始，向上或向下堆叠
    
    # 收集所有子节点
    all_children = []
    for branch_idx, branch in enumerate(branches):
        # ... 收集子节点 ...
    
    # 从上到下堆叠（Y值递增）
    for i, child_info in enumerate(all_children):
        positions[child_key] = {
            'x': column_x, 'y': current_y,
            # ...
        }
        current_y += center_to_center  # Y值递增
```

**修改后的逻辑：**
```python
def _stack_children_vertically(self, branches: List[Dict], column_x: float, side: str) -> Dict:
    positions = {}
    
    # 收集所有子节点（逻辑不变）
    all_children = []
    for branch_idx, branch in enumerate(branches):
        branch_children = branch.get('children', [])
        for child_idx, child in enumerate(branch_children):
            if side == "right":
                actual_branch_idx = branch_idx
            else:
                # 左侧分支索引计算需要调整
                mid_point = len(branches)  # 需要传入总分支数
                actual_branch_idx = mid_point + (len(branches) - 1 - branch_idx)
                # 解释：如果总共有6个分支，左侧有3个
                # branch_idx=0对应最后一个分支(索引5)
                # branch_idx=1对应倒数第二个分支(索引4)
                # branch_idx=2对应倒数第三个分支(索引3)
            
            child_info = {
                'branch_idx': actual_branch_idx,
                # ...
            }
            all_children.append(child_info)
    
    # 关键修改：根据side决定堆叠方向
    if side == "right":
        # 右侧：从上到下（Y值从大到小递减）
        current_y = 0  # 从Y=0开始向下
        for i, child_info in enumerate(all_children):
            # ... 计算位置 ...
            positions[child_key] = {
                'x': column_x, 'y': current_y,
                # ...
            }
            if i < len(all_children) - 1:
                current_y += center_to_center  # Y值递增（向下）
    else:
        # 左侧：从下到上（Y值从小到大递增）
        # 先计算总高度
        total_height = 0
        for i, child_info in enumerate(all_children):
            child_height = self._get_adaptive_node_height(child_info['data']['label'], 'child')
            if i < len(all_children) - 1:
                next_child_info = all_children[i + 1]
                next_child_height = self._get_adaptive_node_height(next_child_info['data']['label'], 'child')
                # 计算间距
                current_branch = child_info['branch_idx']
                next_branch = next_child_info['branch_idx']
                spacing_multiplier = 3.0 if current_branch != next_branch else 1.0
                base_gap = CHILD_SPACING * spacing_multiplier
                center_to_center = (child_height / 2) + base_gap + (next_child_height / 2)
                total_height += center_to_center
        
        # 从底部开始向上堆叠
        current_y = -total_height / 2  # 从底部开始
        for i, child_info in enumerate(all_children):
            # ... 计算位置 ...
            positions[child_key] = {
                'x': column_x, 'y': current_y,
                # ...
            }
            if i < len(all_children) - 1:
                next_child_info = all_children[i + 1]
                next_child_height = self._get_adaptive_node_height(next_child_info['data']['label'], 'child')
                current_branch = child_info['branch_idx']
                next_branch = next_child_info['branch_idx']
                spacing_multiplier = 3.0 if current_branch != next_branch else 1.0
                base_gap = CHILD_SPACING * spacing_multiplier
                center_to_center = (child_height / 2) + base_gap + (next_child_height / 2)
                current_y += center_to_center  # Y值递增（向上）
```

#### 2. 修改 `_simple_balanced_layout` 函数

**需要传入总分支数给 `_stack_children_vertically`：**

```python
def _simple_balanced_layout(self, children: List[Dict], ...):
    num_branches = len(children)
    mid_point = num_branches // 2
    right_branches = children[:mid_point]
    left_branches = children[mid_point:]
    
    # 传入总分支数，用于计算actual_branch_idx
    right_positions = self._stack_children_vertically(
        right_branches, right_children_x, "right", num_branches, mid_point
    )
    left_positions = self._stack_children_vertically(
        left_branches, left_children_x, "left", num_branches, mid_point
    )
```

#### 3. 函数签名修改

```python
def _stack_children_vertically(
    self, 
    branches: List[Dict], 
    column_x: float, 
    side: str,
    total_branches: int,  # 新增参数
    mid_point: int        # 新增参数
) -> Dict:
```

### 优点
1. **保持分支列表顺序不变**：`children` 列表顺序保持原样
2. **只修改子节点位置**：逻辑相对简单
3. **分支位置自动调整**：由于分支位置基于子节点中心计算，会自动符合要求

### 缺点
1. **actual_branch_idx 计算复杂**：需要反转索引映射
2. **需要预计算总高度**：左侧需要先遍历一次计算总高度
3. **代码改动较大**：需要修改函数签名和调用处

### 关键修改点总结

| 文件 | 函数 | 行号 | 修改内容 |
|------|------|------|----------|
| `mind_map_agent.py` | `_stack_children_vertically` | 585-671 | 1. 添加 `total_branches` 和 `mid_point` 参数<br>2. 左侧分支的 `actual_branch_idx` 计算反转<br>3. 左侧子节点从下到上堆叠（Y值递增） |
| `mind_map_agent.py` | `_simple_balanced_layout` | 528-583 | 调用 `_stack_children_vertically` 时传入额外参数 |

---

## 方案三：修改分支分配逻辑

### 核心思路
**反转左侧分支列表，让最后一个分支在最前面，这样堆叠时自然形成从下到上的顺序。**

### 实现原理

#### 1. 修改 `_simple_balanced_layout` 函数

**当前逻辑（第554-557行）：**
```python
# STEP 1: Clean left/right split
mid_point = num_branches // 2
right_branches = children[:mid_point]      # First half → RIGHT side
left_branches = children[mid_point:]       # Second half → LEFT side
```

**修改后的逻辑：**
```python
# STEP 1: Clean left/right split with clockwise ordering
mid_point = num_branches // 2
right_branches = children[:mid_point]      # First half → RIGHT side (保持原顺序)
left_branches = children[mid_point:][::-1] # Second half → LEFT side (反转顺序)
# 解释：
# 假设有6个分支 [0,1,2,3,4,5]
# right_branches = [0,1,2] (索引0,1,2)
# left_branches = [5,4,3] (索引5,4,3，反转后)
# 这样堆叠时，索引5的分支会先处理，位于底部
# 索引3的分支最后处理，位于顶部
```

#### 2. 修改 `_stack_children_vertically` 函数

**需要调整 `actual_branch_idx` 的计算：**

**当前逻辑（第599-603行）：**
```python
# Calculate actual branch index in original children list
if side == "right":
    actual_branch_idx = branch_idx  # Right side: indices 0, 1, 2...
else:
    actual_branch_idx = len(branches) + branch_idx  # Left side: indices continue
```

**修改后的逻辑：**
```python
# Calculate actual branch index in original children list
if side == "right":
    actual_branch_idx = branch_idx  # Right side: indices 0, 1, 2...
else:
    # 左侧分支已反转，需要计算原始索引
    # 如果 left_branches = [5,4,3]，且 branch_idx=0
    # 那么 actual_branch_idx = 5 (最后一个分支)
    # 如果 branch_idx=1，那么 actual_branch_idx = 4
    # 如果 branch_idx=2，那么 actual_branch_idx = 3
    mid_point = num_branches // 2
    # 反转后的索引映射：branch_idx=0 → 原始索引=num_branches-1
    #                   branch_idx=1 → 原始索引=num_branches-2
    #                   ...
    actual_branch_idx = num_branches - 1 - branch_idx
```

**但是，需要传入 `num_branches` 参数：**

```python
def _stack_children_vertically(
    self, 
    branches: List[Dict], 
    column_x: float, 
    side: str,
    num_branches: int  # 新增参数：总分支数
) -> Dict:
    # ...
    for branch_idx, branch in enumerate(branches):
        # ...
        if side == "right":
            actual_branch_idx = branch_idx
        else:
            actual_branch_idx = num_branches - 1 - branch_idx
```

#### 3. 修改调用处

**在 `_simple_balanced_layout` 中：**
```python
# STEP 2: Stack children vertically on each side
right_positions = self._stack_children_vertically(
    right_branches, right_children_x, "right", num_branches
)
left_positions = self._stack_children_vertically(
    left_branches, left_children_x, "left", num_branches
)
```

#### 4. 验证分支位置计算

**`_position_branches_at_mathematical_centers` 函数（第792-843行）不需要修改**，因为：
- 它直接遍历 `children` 列表（原始顺序）
- 通过 `branch_index` 匹配子节点
- 计算数学中心时，左侧分支的子节点已经是从下到上排列，所以分支位置会自动在正确位置

### 布局效果示例

**假设有6个分支 [Branch0, Branch1, Branch2, Branch3, Branch4, Branch5]：**

```
修改前（当前布局）：
右侧：Branch0(上) → Branch1(中) → Branch2(下)
左侧：Branch3(上) → Branch4(中) → Branch5(下)

修改后（顺时针布局）：
右侧：Branch0(上) → Branch1(中) → Branch2(下)  ✓
左侧：Branch5(上) → Branch4(中) → Branch3(下)  ✓
      ↑最后一个分支在左侧最上方
```

**顺时针阅读顺序：**
1. Branch0 (右侧最上方) ✓
2. Branch1 (右侧中间)
3. Branch2 (右侧最下方)
4. Branch3 (左侧最下方)
5. Branch4 (左侧中间)
6. Branch5 (左侧最上方) ✓

### 优点
1. **改动最小**：只需反转左侧分支列表
2. **逻辑清晰**：反转顺序后，堆叠自然形成从下到上
3. **索引映射简单**：`actual_branch_idx = num_branches - 1 - branch_idx`
4. **保持现有计算逻辑**：分支位置计算函数基本不需要修改

### 缺点
1. **需要传入额外参数**：`_stack_children_vertically` 需要 `num_branches`
2. **需要理解反转逻辑**：代码可读性可能稍差

### 关键修改点总结

| 文件 | 函数 | 行号 | 修改内容 |
|------|------|------|----------|
| `mind_map_agent.py` | `_simple_balanced_layout` | 557 | `left_branches = children[mid_point:][::-1]` 反转左侧分支列表 |
| `mind_map_agent.py` | `_stack_children_vertically` | 585-671 | 1. 添加 `num_branches` 参数<br>2. 左侧分支的 `actual_branch_idx` 计算：`num_branches - 1 - branch_idx` |
| `mind_map_agent.py` | `_simple_balanced_layout` | 562-563 | 调用时传入 `num_branches` 参数 |

---

## 两个方案对比

| 对比项 | 方案一 | 方案三 |
|--------|--------|--------|
| **修改复杂度** | 中等（需要预计算高度） | 低（只需反转列表） |
| **代码改动量** | 较大（修改堆叠逻辑） | 较小（修改分配逻辑） |
| **可读性** | 一般（索引映射复杂） | 较好（逻辑直观） |
| **性能影响** | 左侧需要两次遍历 | 无额外遍历 |
| **维护成本** | 较高 | 较低 |
| **推荐度** | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

---

## 推荐方案：方案三

### 理由
1. **实现简单**：只需反转列表和调整索引计算
2. **风险低**：改动点少，容易测试
3. **性能好**：无额外计算开销
4. **易维护**：逻辑清晰，后续修改容易

### 实施步骤
1. 修改 `_simple_balanced_layout` 第557行，反转左侧分支列表
2. 修改 `_stack_children_vertically` 函数签名，添加 `num_branches` 参数
3. 修改 `_stack_children_vertically` 中左侧分支的 `actual_branch_idx` 计算
4. 修改 `_simple_balanced_layout` 中的函数调用，传入 `num_branches`
5. 测试验证：4、6、8、10个分支的情况

---

## 注意事项

### 1. 分支索引一致性
- 确保 `branch_index` 始终指向原始 `children` 列表中的索引
- 连接线生成、验证函数等都依赖 `branch_index`

### 2. 空分支处理
- 如果分支没有子节点，需要确保空分支的位置也符合顺时针顺序
- `_position_branches_at_mathematical_centers` 中的空分支处理逻辑可能需要调整

### 3. 测试场景
- 4个分支：2右2左
- 6个分支：3右3左
- 8个分支：4右4左
- 10个分支：5右5左
- 边界情况：只有2个分支、大量分支等

### 4. 向后兼容
- 检查是否有其他地方依赖分支顺序
- 确保连接线、验证函数等正常工作

---

## 总结

**方案三（修改分支分配逻辑）是最佳选择**，因为：
- ✅ 实现简单，只需反转列表
- ✅ 改动最小，风险低
- ✅ 逻辑清晰，易于理解和维护
- ✅ 性能无影响

**方案一（修改子节点堆叠顺序）作为备选**，如果：
- 需要保持分支列表的原始顺序不变
- 或者有其他业务逻辑依赖分支列表顺序

