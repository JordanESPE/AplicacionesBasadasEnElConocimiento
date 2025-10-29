"""
Search Tree implementation for UTI diagnostic system
"""

from typing import List, Optional, Dict, Any, Set
from collections import deque


class TreeNode:
    """Represents a node in the search tree"""
    
    def __init__(self, node_id: str, data: Any, metadata: Optional[Dict[str, Any]] = None):
        """
        Initialize a tree node
        
        Args:
            node_id: Unique identifier for the node
            data: Data stored in the node
            metadata: Additional metadata for the node
        """
        self.node_id = node_id
        self.data = data
        self.metadata = metadata or {}
        self.children: List['TreeNode'] = []
        self.parent: Optional['TreeNode'] = None
        self.node_type = node_id.split('_')[0] if '_' in node_id else 'unknown'
    
    def add_child(self, child_node: 'TreeNode') -> None:
        """Add a child node"""
        child_node.parent = self
        self.children.append(child_node)
    
    def remove_child(self, child_node: 'TreeNode') -> bool:
        """Remove a child node"""
        if child_node in self.children:
            self.children.remove(child_node)
            child_node.parent = None
            return True
        return False
    
    def get_depth(self) -> int:
        """Get the depth of this node from the root"""
        depth = 0
        current = self.parent
        while current is not None:
            depth += 1
            current = current.parent
        return depth
    
    def get_path_from_root(self) -> List['TreeNode']:
        """Get the path from root to this node"""
        path = []
        current = self
        while current is not None:
            path.insert(0, current)
            current = current.parent
        return path
    
    def is_leaf(self) -> bool:
        """Check if this node is a leaf (has no children)"""
        return len(self.children) == 0
    
    def __str__(self) -> str:
        return f"TreeNode(id={self.node_id}, data={self.data})"
    
    def __repr__(self) -> str:
        return f"TreeNode(id='{self.node_id}', data='{self.data}', children={len(self.children)})"


class SearchTree:
    """Represents a search tree for medical diagnosis"""
    
    def __init__(self):
        """Initialize an empty search tree"""
        self.root: Optional[TreeNode] = None
        self._node_index: Dict[str, TreeNode] = {}
    
    def set_root(self, root_node: TreeNode) -> None:
        """Set the root node of the tree"""
        self.root = root_node
        self._rebuild_index()
    
    def _rebuild_index(self) -> None:
        """Rebuild the node index for fast lookups"""
        self._node_index.clear()
        if self.root:
            self._index_subtree(self.root)
    
    def _index_subtree(self, node: TreeNode) -> None:
        """Recursively index a subtree"""
        self._node_index[node.node_id] = node
        for child in node.children:
            self._index_subtree(child)
    
    def find_node(self, node_id: str) -> Optional[TreeNode]:
        """Find a node by its ID"""
        return self._node_index.get(node_id)
    
    def find_nodes_by_type(self, node_type: str) -> List[TreeNode]:
        """Find all nodes of a specific type"""
        return [node for node in self._node_index.values() 
                if node.node_type == node_type]
    
    def find_nodes_by_data(self, data_pattern: str) -> List[TreeNode]:
        """Find nodes containing specific data pattern"""
        pattern_lower = data_pattern.lower()
        return [node for node in self._node_index.values() 
                if isinstance(node.data, str) and pattern_lower in node.data.lower()]
    
    def get_all_nodes(self) -> List[TreeNode]:
        """Get all nodes in the tree"""
        return list(self._node_index.values())
    
    def get_node_count(self) -> int:
        """Get total number of nodes in the tree"""
        return len(self._node_index)
    
    def get_depth(self) -> int:
        """Get maximum depth of the tree"""
        if not self.root:
            return 0
        
        max_depth = 0
        queue = [(self.root, 0)]
        
        while queue:
            node, depth = queue.pop(0)
            max_depth = max(max_depth, depth)
            
            for child in node.children:
                queue.append((child, depth + 1))
        
        return max_depth
    
    def get_leaves(self) -> List[TreeNode]:
        """Get all leaf nodes in the tree"""
        return [node for node in self._node_index.values() if node.is_leaf()]
    
    def traverse_dfs(self, start_node: Optional[TreeNode] = None) -> List[TreeNode]:
        """
        Perform depth-first traversal of the tree
        
        Args:
            start_node: Starting node (defaults to root)
            
        Returns:
            List of nodes in DFS order
        """
        if start_node is None:
            start_node = self.root
        
        if start_node is None:
            return []
        
        result = []
        stack = [start_node]
        
        while stack:
            node = stack.pop()
            result.append(node)
            
            # Add children in reverse order so left child is processed first
            for child in reversed(node.children):
                stack.append(child)
        
        return result
    
    def traverse_bfs(self, start_node: Optional[TreeNode] = None) -> List[TreeNode]:
        """
        Perform breadth-first traversal of the tree
        
        Args:
            start_node: Starting node (defaults to root)
            
        Returns:
            List of nodes in BFS order
        """
        if start_node is None:
            start_node = self.root
        
        if start_node is None:
            return []
        
        result = []
        queue = deque([start_node])
        
        while queue:
            node = queue.popleft()
            result.append(node)
            
            # Add all children to the queue
            for child in node.children:
                queue.append(child)
        
        return result
    
    def print_tree(self, start_node: Optional[TreeNode] = None, 
                   indent: str = "", is_last: bool = True) -> None:
        """
        Print a visual representation of the tree
        
        Args:
            start_node: Starting node (defaults to root)
            indent: Current indentation
            is_last: Whether this is the last child
        """
        if start_node is None:
            start_node = self.root
        
        if start_node is None:
            print("Empty tree")
            return
        
        # Print current node
        connector = "└── " if is_last else "├── "
        print(f"{indent}{connector}{start_node.node_id}: {start_node.data}")
        
        # Print children
        if start_node.children:
            new_indent = indent + ("    " if is_last else "│   ")
            for i, child in enumerate(start_node.children):
                is_last_child = (i == len(start_node.children) - 1)
                self.print_tree(child, new_indent, is_last_child)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert tree to dictionary representation"""
        if not self.root:
            return {}
        
        def node_to_dict(node: TreeNode) -> Dict[str, Any]:
            return {
                'node_id': node.node_id,
                'data': node.data,
                'metadata': node.metadata,
                'children': [node_to_dict(child) for child in node.children]
            }
        
        return {
            'root': node_to_dict(self.root),
            'node_count': self.get_node_count(),
            'max_depth': self.get_depth()
        }