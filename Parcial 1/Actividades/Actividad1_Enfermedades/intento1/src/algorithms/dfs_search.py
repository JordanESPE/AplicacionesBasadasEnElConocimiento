"""
Depth-First Search algorithm for medical diagnosis tree
"""

from typing import List, Dict, Any, Set
from ..models.search_tree import SearchTree, TreeNode


class DFSSearch:
    """Depth-First Search implementation for diagnostic search trees"""
    
    def __init__(self):
        """Initialize DFS search algorithm"""
        self.visited_nodes: Set[str] = set()
        self.search_path: List[TreeNode] = []
        self.found_nodes: List[TreeNode] = []
    
    def search(self, tree: SearchTree, target_nodes: List[str]) -> Dict[str, Any]:
        """
        Perform DFS search for target nodes in the tree
        
        Args:
            tree: Search tree to search in
            target_nodes: List of node IDs to find
            
        Returns:
            Dictionary with search results
        """
        # Reset search state
        self.visited_nodes.clear()
        self.search_path.clear()
        self.found_nodes.clear()
        
        if not tree.root:
            return self._create_empty_result()
        
        # Convert target nodes to set for faster lookup
        target_set = set(target_nodes)
        
        # Start DFS from root
        self._dfs_recursive(tree.root, target_set)
        
        return {
            'algorithm': 'DFS',
            'found_nodes': self.found_nodes.copy(),
            'search_path': self.search_path.copy(),
            'nodes_visited': len(self.visited_nodes),
            'targets_found': len(self.found_nodes),
            'total_targets': len(target_nodes),
            'success_rate': len(self.found_nodes) / len(target_nodes) if target_nodes else 0.0
        }
    
    def _dfs_recursive(self, node: TreeNode, target_set: Set[str]) -> bool:
        """
        Recursive DFS implementation
        
        Args:
            node: Current node being visited
            target_set: Set of target node IDs to find
            
        Returns:
            True if any target was found in this subtree
        """
        # Mark node as visited
        self.visited_nodes.add(node.node_id)
        self.search_path.append(node)
        
        # Check if this node is a target
        found_target = False
        if node.node_id in target_set:
            self.found_nodes.append(node)
            found_target = True
        
        # Search in children (depth-first)
        for child in node.children:
            if child.node_id not in self.visited_nodes:
                if self._dfs_recursive(child, target_set):
                    found_target = True
        
        return found_target
    
    def search_iterative(self, tree: SearchTree, target_nodes: List[str]) -> Dict[str, Any]:
        """
        Iterative DFS search implementation
        
        Args:
            tree: Search tree to search in
            target_nodes: List of node IDs to find
            
        Returns:
            Dictionary with search results
        """
        # Reset search state
        self.visited_nodes.clear()
        self.search_path.clear()
        self.found_nodes.clear()
        
        if not tree.root:
            return self._create_empty_result()
        
        target_set = set(target_nodes)
        stack = [tree.root]
        
        while stack:
            node = stack.pop()
            
            # Skip if already visited
            if node.node_id in self.visited_nodes:
                continue
            
            # Mark as visited
            self.visited_nodes.add(node.node_id)
            self.search_path.append(node)
            
            # Check if target
            if node.node_id in target_set:
                self.found_nodes.append(node)
            
            # Add children to stack (reverse order for left-to-right traversal)
            for child in reversed(node.children):
                if child.node_id not in self.visited_nodes:
                    stack.append(child)
        
        return {
            'algorithm': 'DFS_Iterative',
            'found_nodes': self.found_nodes.copy(),
            'search_path': self.search_path.copy(),
            'nodes_visited': len(self.visited_nodes),
            'targets_found': len(self.found_nodes),
            'total_targets': len(target_nodes),
            'success_rate': len(self.found_nodes) / len(target_nodes) if target_nodes else 0.0
        }
    
    def search_with_path_to_targets(self, tree: SearchTree, target_nodes: List[str]) -> Dict[str, Any]:
        """
        DFS search that returns paths to all found targets
        
        Args:
            tree: Search tree to search in
            target_nodes: List of node IDs to find
            
        Returns:
            Dictionary with search results including paths to targets
        """
        if not tree.root:
            return self._create_empty_result()
        
        target_set = set(target_nodes)
        target_paths = {}
        visited = set()
        
        def dfs_with_path(node: TreeNode, path: List[TreeNode]) -> None:
            if node.node_id in visited:
                return
            
            visited.add(node.node_id)
            current_path = path + [node]
            
            # Check if this is a target
            if node.node_id in target_set:
                target_paths[node.node_id] = current_path.copy()
            
            # Continue search in children
            for child in node.children:
                dfs_with_path(child, current_path)
        
        dfs_with_path(tree.root, [])
        
        # Extract found nodes
        found_nodes = []
        all_path_nodes = []
        
        for target_id, path in target_paths.items():
            if path:
                found_nodes.append(path[-1])  # Target node is last in path
                all_path_nodes.extend(path)
        
        return {
            'algorithm': 'DFS_WithPaths',
            'found_nodes': found_nodes,
            'search_path': list(dict.fromkeys(all_path_nodes)),  # Remove duplicates while preserving order
            'target_paths': target_paths,
            'nodes_visited': len(visited),
            'targets_found': len(found_nodes),
            'total_targets': len(target_nodes),
            'success_rate': len(found_nodes) / len(target_nodes) if target_nodes else 0.0
        }
    
    def _create_empty_result(self) -> Dict[str, Any]:
        """Create empty search result"""
        return {
            'algorithm': 'DFS',
            'found_nodes': [],
            'search_path': [],
            'nodes_visited': 0,
            'targets_found': 0,
            'total_targets': 0,
            'success_rate': 0.0
        }
    
    def get_search_statistics(self) -> Dict[str, Any]:
        """Get statistics about the last search performed"""
        return {
            'nodes_visited': len(self.visited_nodes),
            'path_length': len(self.search_path),
            'targets_found': len(self.found_nodes),
            'visited_node_ids': list(self.visited_nodes),
            'search_path_ids': [node.node_id for node in self.search_path],
            'found_node_ids': [node.node_id for node in self.found_nodes]
        }