# Problem Set 4A
# Name:
# Collaborators:

from tree import Node # Imports the Node object used to construct trees

# Part A0: Data representation
# Fill out the following variables correctly.
# If correct, the test named test_data_representation should pass.
tree1 = Node(8, Node(2, Node(1), Node(6)), Node(10)) #TODO
tree2 = Node(7, Node(2, Node(1), Node(5, Node(3), Node(6))), Node(9, Node(8), Node(10))) #TODO
tree3 = Node(5, Node(3, Node(2), Node(4)), Node(14, Node(12), Node(21, Node(20), Node(26)))) #TODO

def find_tree_height(tree):
    '''
    Find the height of the given tree
    Input:
        tree: An element of type Node constructing a tree
    Output:
        The integer depth of the tree
    '''
    if tree is None:
        return -1
    else:
        left_height = find_tree_height(tree.get_left_child())
        right_height = find_tree_height(tree.get_right_child())
        return max(left_height, right_height) + 1
    '''
    我总感觉使用递归方法的函数有种“半完成”的感觉,总觉得有问题但说不出在哪儿

        你不需要在脑海中追踪每一次函数调用(这会让你精神崩溃)。你只需要相信两根柱石:
        柱石一:基线条件 (Base Case) —— “锚”
        这是递归的“刹车”。
        你必须百分之百确定,当递归到达最简单的、不能再分解的情况时,它能直接返回一个正确答案,而不再调用自己。
        在 find_tree_height 中,基线条件是 if tree is None: return -1。
        问自己: “这个最简单的情况正确吗？” 是的,一个空树(None)的高度是 -1。这是我们定义的“事实”,是我们的“锚”。没有这个锚,递归就会无限进行下去,直到内存溢出 (RecursionError)。
        柱石二:递归步骤 (Recursive Step) —— “链条”
        这是递归的“推进器”。
        你必须百分之百确定这一步做了两件事:
        问题在变小: 它调用的自己,处理的是一个更小、更接近基线条件的问题。(例如:tree.get_left_child() 绝对比 tree 本身更小,更接近 None)。
        逻辑是正确的: 你必须**“信仰”(Leap of Faith)find_tree_height(tree.left) 会信守承诺**,返回左子树的正确高度。然后,你只需要保证你组合这些结果的逻辑是正确的。
        组合逻辑是:1 + max(left_height, right_height)。
        问自己: “这个组合逻辑正确吗？” 是的,一个节点的高度,确实等于 1(它自己到子树的边)加上它所有子树中最高的那个。

        总结:如何“信任”递归
        不要去追踪递归的过程,而去信任递归的承诺。
        你的 find_tree_height 函数对外界有一个“承诺”(或“合同”):“你给我一个树,我保证还你一个正确的高度。”
        当你在这个函数内部写 left_height = find_tree_height(tree.left) 时,你就是在使用这个承诺。
        不要想: “哦天哪,这里又调用了自己,它会进去,然后又去检查 is None,然后再调用它的左边,我的大脑乱了...”
        要这样想: “我需要左子树的高度。find_tree_height 这个函数(恰好是‘我自己’)承诺过能做到这一点。所以我就调用它,然后相信它会把正确的高度(一个数字)返回给 left_height。我不需要关心它是怎么做到的。我只需要关心拿到这个数字后,我该怎么用它(即 1 + max(...))。”
        你只需要验证**基线(锚)和当前这一步的逻辑(链条)**是正确的,然后你就可以像信任多米诺骨牌一样,相信整个链条会完美倒下。
    '''


def is_heap(tree, compare_func):
    '''
    Determines if the tree is a max or min heap depending on compare_func
    Inputs:
        tree: An element of type Node constructing a tree
        compare_func: a function that compares the child node value to the parent node value
            i.e. op(child_value,parent_value) for a max heap would return True if child_value < parent_value and False otherwise
                 op(child_value,parent_value) for a min meap would return True if child_value > parent_value and False otherwise
    Output:
        True if the entire tree satisfies the compare_func function; False otherwise
    '''

    '''
        自己：
        compare_func函数接收 ①子节点值, ②父节点值, 返回是否满足堆的条件. 不用考虑是 最大堆 还是 最小堆
        is_heap函数接收 ① 树 ②compare_func, 返回 这个树 是否是堆
        gemini:
        这个模式，可以被总结为：
        Solve(Tree) = Combine( Work(Root), Solve(Left_Subtree), Solve(Right_Subtree) )
        翻译成 is_heap 函数就是：
        is_heap(Tree) = (Root_vs_Children_OK) AND is_heap(Left_Subtree) AND is_heap(Right_Subtree)
        is_heap(Left_Subtree) 就是 left_check_ok。
        is_heap(Right_Subtree) 就是 right_check_ok。
        Root_vs_Children_OK 就是你在递归之前做的 if not compare_func(...) 检查。
    '''
    # TODO: Remove pass and write your code here
    if tree is None:
        return True # 终止条件
    parent_value = tree.get_value()
    left_child_tree = tree.get_left_child()
    right_child_tree = tree.get_right_child()
    left_child_check = True # 检查左子树，先假设为真
    if left_child_tree is not None:
        if not compare_func(left_child_tree.get_value(), parent_value): # 检查当前节点是否满足堆的条件；若不满足，则直接返回false
            return False
        left_child_check = is_heap(left_child_tree, compare_func) # 如果当前节点满足堆的条件，那么继续递归检查左子树余下的部分
    right_child_check = True # 继续检查右子树，先假设为真
    if right_child_tree is not None:
        if not compare_func(right_child_tree.get_value(), parent_value):
            return False
        right_child_check = is_heap(right_child_tree, compare_func)
    return left_child_check and right_child_check


if __name__ == '__main__':
    # You can use this part for your own testing and debugging purposes.
    # IMPORTANT: Do not erase the pass statement below if you do not add your own code
    pass


