"""
Breadth-First Search algorithm for medical diagnosis tree
"""

from typing import List, Dict, Any, Set
from collections import deque
from ..models.search_tree import SearchTree, TreeNode


class BFSSearch:
    """Breadth-First Search implementation for diagnostic search trees"""
    
    def __init__(self):
        """Initialize BFS search algorithm"""
        self.visited_nodes: Set[str] = set()
        self.search_path: List[TreeNode] = []
        self.found_nodes: List[TreeNode] = []
    
    def search(self, tree: SearchTree, target_nodes: List[str]) -> Dict[str, Any]:
        """
        Perform BFS search for target nodes in the tree
        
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
        
        # Initialize BFS queue
        queue = deque([tree.root])
        self.visited_nodes.add(tree.root.node_id)
        
        # Perform BFS
        while queue:
            node = queue.popleft()
            self.search_path.append(node)
            
            # Check if this node is a target
            if node.node_id in target_set:
                self.found_nodes.append(node)
            
            # Add unvisited children to queue
            for child in node.children:
                if child.node_id not in self.visited_nodes:
                    self.visited_nodes.add(child.node_id)
                    queue.append(child)
        
        return {
            'algorithm': 'BFS',
            'found_nodes': self.found_nodes.copy(),
            'search_path': self.search_path.copy(),
            'nodes_visited': len(self.visited_nodes),
            'targets_found': len(self.found_nodes),
            'total_targets': len(target_nodes),
            'success_rate': len(self.found_nodes) / len(target_nodes) if target_nodes else 0.0
        }
    
    def search_by_levels(self, tree: SearchTree, target_nodes: List[str]) -> Dict[str, Any]:
        """
        BFS search that processes nodes level by level
        
        Args:
            tree: Search tree to search in
            target_nodes: List of node IDs to find
            
        Returns:
            Dictionary with search results including level information
        """
        # Reset search state
        self.visited_nodes.clear()
        self.search_path.clear()
        self.found_nodes.clear()
        
        if not tree.root:
            return self._create_empty_result()
        
        target_set = set(target_nodes)
        levels = []
        current_level = [tree.root]
        self.visited_nodes.add(tree.root.node_id)
        level_number = 0
        
        while current_level:
            next_level = []
            level_nodes = []
            
            # Process all nodes in current level
            for node in current_level:
                self.search_path.append(node)
                level_nodes.append(node)
                
                # Check if target
                if node.node_id in target_set:
                    self.found_nodes.append(node)
                
                # Add children to next level
                for child in node.children:
                    if child.node_id not in self.visited_nodes:
                        self.visited_nodes.add(child.node_id)
                        next_level.append(child)
            
            levels.append({
                'level': level_number,
                'nodes': level_nodes,
                'node_count': len(level_nodes),
                'found_targets': [node for node in level_nodes if node.node_id in target_set]
            })
            
            current_level = next_level
            level_number += 1
        
        return {
            'algorithm': 'BFS_ByLevels',
            'found_nodes': self.found_nodes.copy(),
            'search_path': self.search_path.copy(),
            'levels': levels,
            'max_depth_reached': level_number - 1,
            'nodes_visited': len(self.visited_nodes),
            'targets_found': len(self.found_nodes),
            'total_targets': len(target_nodes),
            'success_rate': len(self.found_nodes) / len(target_nodes) if target_nodes else 0.0
        }
    
    def search_with_distance(self, tree: SearchTree, target_nodes: List[str]) -> Dict[str, Any]:
        """
        BFS search that tracks distance from root to each target
        
        Args:
            tree: Search tree to search in
            target_nodes: List of node IDs to find
            
        Returns:
            Dictionary with search results including distances
        """
        if not tree.root:
            return self._create_empty_result()
        
        target_set = set(target_nodes)
        target_distances = {}
        visited = set()
        queue = deque([(tree.root, 0)])  # (node, distance)
        search_path = []
        found_nodes = []
        
        visited.add(tree.root.node_id)
        
        while queue:
            node, distance = queue.popleft()
            search_path.append(node)
            
            # Check if target
            if node.node_id in target_set:
                found_nodes.append(node)
                target_distances[node.node_id] = distance
            
            # Add children with increased distance
            for child in node.children:
                if child.node_id not in visited:
                    visited.add(child.node_id)
                    queue.append((child, distance + 1))
        
        return {
            'algorithm': 'BFS_WithDistance',
            'found_nodes': found_nodes,
            'search_path': search_path,
            'target_distances': target_distances,
            'nodes_visited': len(visited),
            'targets_found': len(found_nodes),
            'total_targets': len(target_nodes),
            'success_rate': len(found_nodes) / len(target_nodes) if target_nodes else 0.0,
            'average_distance': sum(target_distances.values()) / len(target_distances) if target_distances else 0.0
        }
    
    def search_shortest_paths(self, tree: SearchTree, target_nodes: List[str]) -> Dict[str, Any]:
        """
        BFS search that finds shortest paths to all targets
        
        Args:
            tree: Search tree to search in
            target_nodes: List of node IDs to find
            
        Returns:
            Dictionary with search results including shortest paths
        """
        if not tree.root:
            return self._create_empty_result()
        
        target_set = set(target_nodes)
        target_paths = {}
        visited = set()
        queue = deque([(tree.root, [tree.root])])  # (node, path_to_node)
        all_search_nodes = []
        found_nodes = []
        
        visited.add(tree.root.node_id)
        
        while queue:
            node, path = queue.popleft()
            all_search_nodes.append(node)
            
            # Check if target
            if node.node_id in target_set:
                found_nodes.append(node)
                target_paths[node.node_id] = path.copy()
            
            # Add children with extended path
            for child in node.children:
                if child.node_id not in visited:
                    visited.add(child.node_id)
                    new_path = path + [child]
                    queue.append((child, new_path))
        
        return {
            'algorithm': 'BFS_ShortestPaths',
            'found_nodes': found_nodes,
            'search_path': all_search_nodes,
            'target_paths': target_paths,
            'nodes_visited': len(visited),
            'targets_found': len(found_nodes),
            'total_targets': len(target_nodes),
            'success_rate': len(found_nodes) / len(target_nodes) if target_nodes else 0.0,
            'path_lengths': {target_id: len(path) - 1 for target_id, path in target_paths.items()}
        }
    
    def _create_empty_result(self) -> Dict[str, Any]:
        """Create empty search result"""
        return {
            'algorithm': 'BFS',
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