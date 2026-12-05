from pathlib import Path

class inventory_management:
    def __init__(self, input_name):
        self.fresh = 0
        self.ranges = []
        self.numbers = []
        self.local_dir = Path(__file__).resolve().parent
        self.input_path =  self.local_dir / input_name
        self.load_input()
    def load_input(self):
        with open(self.input_path, 'r', encoding="utf-8") as f:
            for line in f: 
                raw_line = line.strip()
                if not raw_line:
                    continue
                if '-' in raw_line:
                    start,end = raw_line.split('-') 
                    self.ranges.append((int(start), int(end)))
                else:
                    self.numbers.append(int(raw_line))
    class intervalNode:
        def __init__(self, start, end):
            self.start = start
            self.end = end
            self.left = None
            self.right = None
        def update(self, new_start, new_end):
            self.start = min(self.start, new_start)
            self.end = max(self.end, new_end)
    class intervalTree:
        def __init__(self):
            self.root = None
            self.count = 0
        def _insert_helper(self, node, start, end):
            if start > node.end:
                if node.right is None:
                    node.right = inventory_management.intervalNode(start, end)
                else: 
                    self._insert_helper(node.right, start, end)
            elif end < node.start:
                if node.left is None:
                    node.left = inventory_management.intervalNode(start, end)
                else:
                    self._insert_helper(node.left, start, end)
            else: 
                node.update(start, end)
        def insert(self, start, end):
            if self.root is None:
                self.root = inventory_management.intervalNode(start, end)
            else: 
                self._insert_helper(self.root, start, end)
        def count_numbers(self, node=None):
            if node is None:
                node = self.root
            if node is not None:
                self.count += node.end-node.start +1
                if node.left is not None:
                    self.count_numbers(node.left)
                if node.right is not None:
                    self.count_numbers(node.right)
            
        def print_tree(self, node=None, level=0, prefix = "Root:"):
            if node is None:
                node = self.root
            if node is not None:
                print(' ' * (level * 4) + prefix + f'[{node.start}, {node.end}]')
                if node.left is not None: 
                    self.print_tree(node.left, level + 1, prefix="L---")
                elif node.left is None:
                    print(' ' * ((level+1) * 4) + "L--- None")
                if node.right is not None:
                    self.print_tree(node.right, level + 1, prefix="R---")
                elif node.right is None:
                    print(' ' * ((level+1) * 4) + "R--- None")

    def part2_solution(self):
        '''Part 2: count all numbers in the ranges. No need to use self.numbers. 
        Want to solve it using tree structure
        Departure: want to add the node only if it's not covered by existing ranges
        '''
        tree = self.intervalTree()
        self.ranges.sort()
        for start, end in self.ranges:
            tree.insert(start, end)
        # tree.print_tree()
        tree.count_numbers()
        print(f"Total count of numbers included in the tree is {tree.count}.")
    def part1_solution(self):
        '''Part 1: Count how many numbers are within any of the ranges'''
        for number in self.numbers:
            for start, end in self.ranges:
                if start <= number <= end:
                    self.fresh += 1
                    break
        return self.fresh
# ===== MAIN CODE =====
filename = "D5_input.txt"
manager = inventory_management(filename)
part_2 = manager.part2_solution()
# part_1 = manager.part1_solution()
# print(f"Part 1: The number of fresh items is {part_1}.")