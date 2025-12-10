# 思维导图数据格式说明

本文档说明思维导图中LLM返回的数据格式和布局计算后的数据格式。

## 一、LLM返回的数据格式

LLM（大语言模型）返回的原始数据是一个JSON对象，包含思维导图的结构信息。

### 数据格式

```json
{
  "topic": "中心主题",
  "children": [
    {
      "id": "branch_1",
      "label": "分支1标签",
      "children": [
        {"id": "sub_1_1", "label": "子项1.1"},
        {"id": "sub_1_2", "label": "子项1.2"}
      ]
    },
    {
      "id": "branch_2",
      "label": "分支2标签",
      "children": [
        {"id": "sub_2_1", "label": "子项2.1"}
      ]
    },
    {
      "id": "branch_3",
      "label": "分支3标签",
      "children": [
        {"id": "sub_3_1", "label": "子项3.1"}
      ]
    },
    {
      "id": "branch_4",
      "label": "分支4标签",
      "children": [
        {"id": "sub_4_1", "label": "子项4.1"}
      ]
    }
  ]
}
```

### 字段说明

- **topic** (string): 中心主题文本，必须使用用户原始输入，不做修改
- **children** (array): 主分支数组，必须是4、6或8个分支（偶数）
  - **id** (string): 分支的唯一标识符
  - **label** (string): 分支的显示文本
  - **children** (array): 子项数组（可选）
    - **id** (string): 子项的唯一标识符
    - **label** (string): 子项的显示文本

### 示例

```json
{
  "topic": "Python编程",
  "children": [
    {
      "id": "fen_zhi_1",
      "label": "基础语法",
      "children": [
        {"id": "zi_xiang_1_1", "label": "变量与数据类型"},
        {"id": "zi_xiang_1_2", "label": "控制流语句"}
      ]
    },
    {
      "id": "fen_zhi_2",
      "label": "面向对象",
      "children": [
        {"id": "zi_xiang_2_1", "label": "类与对象"}
      ]
    }
  ]
}
```

## 二、布局计算后的数据格式

经过 `MindMapAgent._generate_mind_map_layout()` 方法处理后，数据被转换为包含位置信息的布局数据。

### 数据格式

布局数据存储在 `spec['_layout']` 中，结构如下：

```json
{
  "algorithm": "simple_balanced_layout",
  "positions": {
    "topic": {
      "x": 0,
      "y": 0,
      "width": 120.5,
      "height": 40,
      "text": "中心主题",
      "node_type": "topic",
      "angle": 0
    },
    "branch_0": {
      "x": 200.5,
      "y": -50.2,
      "width": 100.3,
      "height": 35,
      "text": "分支1标签",
      "node_type": "branch",
      "branch_index": 0,
      "angle": 0
    },
    "child_0_0": {
      "x": 350.8,
      "y": -80.5,
      "width": 90.2,
      "height": 30,
      "text": "子项1.1",
      "node_type": "child",
      "branch_index": 0,
      "child_index": 0,
      "angle": 0
    },
    "child_0_1": {
      "x": 350.8,
      "y": -30.2,
      "width": 95.5,
      "height": 30,
      "text": "子项1.2",
      "node_type": "child",
      "branch_index": 0,
      "child_index": 1,
      "angle": 0
    }
  },
  "connections": [
    {
      "type": "topic_to_branch",
      "from": {
        "x": 0,
        "y": 0,
        "type": "topic"
      },
      "to": {
        "x": 200.5,
        "y": -50.2,
        "type": "branch"
      },
      "branch_index": 0,
      "stroke_width": 3
    },
    {
      "type": "branch_to_child",
      "from": {
        "x": 200.5,
        "y": -50.2,
        "type": "branch"
      },
      "to": {
        "x": 350.8,
        "y": -80.5,
        "type": "child"
      },
      "branch_index": 0,
      "child_index": 0,
      "stroke_width": 2
    }
  ],
  "params": {
    "leftChildrenX": -350.8,
    "leftBranchesX": -200.5,
    "topicX": 0,
    "topicY": 0,
    "rightBranchesX": 200.5,
    "rightChildrenX": 350.8,
    "numBranches": 4,
    "numChildren": 5,
    "baseWidth": 800,
    "baseHeight": 600,
    "width": 1200,
    "height": 800,
    "padding": 80,
    "background": "#f5f5f5"
  }
}
```

### 字段详细说明

#### 1. algorithm (string)
布局算法名称，当前使用 `"simple_balanced_layout"`

#### 2. positions (object)
所有节点的位置信息字典，键名规则：
- `"topic"`: 中心主题节点
- `"branch_{index}"`: 分支节点，index为分支索引（0开始）
- `"child_{branch_index}_{child_index}"`: 子项节点

每个位置对象包含：
- **x** (float): 节点中心X坐标（像素）
- **y** (float): 节点中心Y坐标（像素）
- **width** (float): 节点宽度（像素）
- **height** (float): 节点高度（像素）
- **text** (string): 节点显示的文本
- **node_type** (string): 节点类型，可选值：
  - `"topic"`: 中心主题
  - `"branch"`: 分支
  - `"child"`: 子项
- **branch_index** (int, 可选): 所属分支的索引（仅branch和child类型）
- **child_index** (int, 可选): 在分支中的索引（仅child类型）
- **angle** (float): 节点角度（度），通常为0

#### 3. connections (array)
连接线数组，描述节点之间的连线关系。

每个连接对象包含：
- **type** (string): 连接类型
  - `"topic_to_branch"`: 从中心主题到分支
  - `"branch_to_child"`: 从分支到子项
- **from** (object): 起始节点位置
  - **x** (float): X坐标
  - **y** (float): Y坐标
  - **type** (string): 节点类型
- **to** (object): 目标节点位置
  - **x** (float): X坐标
  - **y** (float): Y坐标
  - **type** (string): 节点类型
- **branch_index** (int): 关联的分支索引
- **child_index** (int, 可选): 关联的子项索引（仅branch_to_child类型）
- **stroke_width** (int): 线条宽度（像素）

#### 4. params (object)
布局参数和元数据：
- **leftChildrenX** (float): 左侧子项列的X坐标
- **leftBranchesX** (float): 左侧分支列的X坐标
- **topicX** (float): 中心主题X坐标（通常为0）
- **topicY** (float): 中心主题Y坐标（通常为0）
- **rightBranchesX** (float): 右侧分支列的X坐标
- **rightChildrenX** (float): 右侧子项列的X坐标
- **numBranches** (int): 分支总数
- **numChildren** (int): 子项总数
- **baseWidth** (int): 基础画布宽度
- **baseHeight** (int): 基础画布高度
- **width** (int): 推荐画布宽度
- **height** (int): 推荐画布高度
- **padding** (int): 画布内边距
- **background** (string): 背景颜色（十六进制）

## 三、数据转换流程

1. **LLM生成原始结构** (`_generate_mind_map_spec`)
   - 输入：用户提示文本
   - 输出：包含topic和children的JSON结构

2. **布局计算** (`_generate_mind_map_layout`)
   - 输入：topic字符串和children数组
   - 处理步骤：
     - 计算列位置（左右分支和子项的位置）
     - 使用简单平衡布局系统分配节点位置
     - 生成连接线数据
     - 将所有位置居中到(0,0)
     - 计算推荐画布尺寸
   - 输出：包含positions、connections、params的布局对象

3. **增强规格** (`enhance_spec`)
   - 将布局数据添加到原始spec中
   - 添加 `_layout` 和 `_recommended_dimensions` 字段
   - 返回增强后的spec对象

## 四、坐标系统说明

- **原点位置**: 中心主题位于(0, 0)
- **X轴方向**: 
  - 右侧为正（分支和子项在右侧）
  - 左侧为负（分支和子项在左侧）
- **Y轴方向**:
  - 上方为负
  - 下方为正
- **节点定位**: 所有坐标表示节点的中心点位置

## 五、布局算法特点

当前使用的 `simple_balanced_layout` 算法特点：

1. **分支分配**: 前一半分支分配到右侧，后一半分配到左侧
2. **垂直堆叠**: 子项在各自列中垂直堆叠
3. **高度平衡**: 自动平衡左右两侧的高度差异
4. **数学中心对齐**: 分支位置位于其子项的数学中心
5. **居中处理**: 所有节点最终居中到(0,0)周围

## 六、相关代码位置

- **LLM提示词**: `prompts/mind_maps.py`
- **布局计算**: `agents/mind_maps/mind_map_agent.py`
  - `_generate_mind_map_layout()`: 主布局生成方法
  - `_simple_balanced_layout()`: 简单平衡布局算法
  - `_generate_connections()`: 连接线生成
  - `_compute_recommended_dimensions()`: 画布尺寸计算




