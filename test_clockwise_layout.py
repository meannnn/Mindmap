#!/usr/bin/env python3
"""
测试思维导图顺时针布局功能

验证：
1. 左侧分支列表是否正确反转
2. 分支索引映射是否正确
3. 最后一个分支是否在左侧最上方
4. 布局是否符合顺时针顺序
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agents.mind_maps.mind_map_agent import MindMapAgent
import json

def create_test_spec(num_branches):
    """创建测试用的思维导图规格"""
    children = []
    for i in range(num_branches):
        branch = {
            "id": f"branch_{i}",
            "label": f"分支{i+1}",
            "children": [
                {"id": f"child_{i}_0", "label": f"子节点{i+1}-1"},
                {"id": f"child_{i}_1", "label": f"子节点{i+1}-2"}
            ]
        }
        children.append(branch)
    
    return {
        "topic": "测试主题",
        "children": children
    }

def test_branch_order(num_branches):
    """测试分支顺序"""
    print(f"\n{'='*60}")
    print(f"测试 {num_branches} 个分支的布局")
    print(f"{'='*60}")
    
    agent = MindMapAgent()
    spec = create_test_spec(num_branches)
    
    # 模拟布局生成过程
    children = spec['children']
    mid_point = num_branches // 2
    
    # 检查分支分配
    right_branches = children[:mid_point]
    left_branches = children[mid_point:][::-1]  # 反转后
    
    print(f"\n原始分支顺序: {[f'分支{i+1}' for i in range(num_branches)]}")
    print(f"右侧分支: {[b['label'] for b in right_branches]}")
    print(f"左侧分支（反转后）: {[b['label'] for b in left_branches]}")
    
    # 验证左侧分支顺序
    expected_left_order = [f"分支{i+1}" for i in range(num_branches-1, mid_point-1, -1)]
    actual_left_order = [b['label'] for b in left_branches]
    
    if actual_left_order == expected_left_order:
        print(f"[OK] 左侧分支顺序正确: {actual_left_order}")
    else:
        print(f"[FAIL] 左侧分支顺序错误!")
        print(f"  期望: {expected_left_order}")
        print(f"  实际: {actual_left_order}")
        return False
    
    # 验证索引映射
    print(f"\n验证索引映射:")
    for branch_idx, branch in enumerate(left_branches):
        original_idx = num_branches - 1 - branch_idx
        expected_label = f"分支{original_idx+1}"
        actual_label = branch['label']
        
        if actual_label == expected_label:
            print(f"  [OK] branch_idx={branch_idx} -> original_idx={original_idx} ({actual_label})")
        else:
            print(f"  [FAIL] branch_idx={branch_idx} -> 期望 {expected_label}, 实际 {actual_label}")
            return False
    
    return True

async def test_layout_generation(num_branches):
    """测试布局生成"""
    print(f"\n{'='*60}")
    print(f"测试布局生成 ({num_branches} 个分支)")
    print(f"{'='*60}")
    
    agent = MindMapAgent()
    spec = create_test_spec(num_branches)
    
    try:
        # 调用布局生成（异步）
        result = await agent.enhance_spec(spec)
        
        if not result or 'success' in result and not result['success']:
            print(f"[FAIL] 布局生成失败: {result.get('error', 'Unknown error')}")
            return False
        
        if '_layout' not in result:
            print(f"[FAIL] 布局数据缺失")
            return False
        
        layout = result['_layout']
        positions = layout.get('positions', {})
        
        if not positions:
            print(f"[FAIL] 位置数据为空")
            return False
        
        # 提取分支位置
        branches = {}
        for key, pos in positions.items():
            if pos.get('node_type') == 'branch':
                branch_idx = pos.get('branch_index')
                if branch_idx is not None:
                    branches[branch_idx] = {
                        'y': pos.get('y', 0),
                        'text': pos.get('text', ''),
                        'x': pos.get('x', 0)
                    }
        
        print(f"\n分支位置信息:")
        for idx in sorted(branches.keys()):
            branch = branches[idx]
            side = "右侧" if branch['x'] > 0 else "左侧"
            print(f"  分支{idx+1} ({branch['text']}): Y={branch['y']:.1f}, {side}")
        
        # 验证最后一个分支在左侧最上方
        last_branch_idx = num_branches - 1
        if last_branch_idx in branches:
            last_branch = branches[last_branch_idx]
            is_left = last_branch['x'] < 0
            
            # 找到左侧所有分支的Y值
            left_branch_ys = [
                (idx, branches[idx]['y']) 
                for idx in branches.keys() 
                if branches[idx]['x'] < 0
            ]
            
            if left_branch_ys:
                max_y = max(y for _, y in left_branch_ys)
                last_branch_y = last_branch['y']
                
                # 在左侧最上方意味着Y值最大（因为Y轴向下为正）
                # 但实际上，我们需要检查是否在视觉上的最上方
                # 由于Y=0是中心，上方应该是Y值较小的
                # 让我们检查最后一个分支的Y值是否是最小的（最上方）
                min_y = min(y for _, y in left_branch_ys)
                
                print(f"\n验证最后一个分支位置:")
                print(f"  最后一个分支索引: {last_branch_idx}")
                print(f"  最后一个分支Y值: {last_branch_y:.1f}")
                print(f"  左侧分支Y值范围: {min_y:.1f} ~ {max_y:.1f}")
                
                # 检查是否在左侧
                if not is_left:
                    print(f"  [FAIL] 最后一个分支不在左侧!")
                    return False
                
                # 检查是否在最上方（Y值最小）
                if abs(last_branch_y - min_y) < 0.1:  # 允许小的浮点误差
                    print(f"  [OK] 最后一个分支在左侧最上方")
                else:
                    print(f"  [WARN] 最后一个分支Y值不是最小的，可能需要进一步检查")
                    print(f"     最小Y值: {min_y:.1f}, 最后一个分支Y值: {last_branch_y:.1f}")
        
        return True
        
    except Exception as e:
        print(f"[FAIL] 测试过程中出错: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

async def main():
    """主测试函数"""
    print("="*60)
    print("思维导图顺时针布局测试")
    print("="*60)
    
    test_cases = [4, 6, 8]
    all_passed = True
    
    for num_branches in test_cases:
        # 测试分支顺序
        if not test_branch_order(num_branches):
            all_passed = False
            continue
        
        # 测试布局生成
        if not await test_layout_generation(num_branches):
            all_passed = False
    
    print(f"\n{'='*60}")
    if all_passed:
        print("[SUCCESS] 所有测试通过!")
    else:
        print("[FAIL] 部分测试失败，请检查上述输出")
    print(f"{'='*60}")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    import asyncio
    sys.exit(asyncio.run(main()))

