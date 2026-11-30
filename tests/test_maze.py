import unittest
from graphs.maze import generate_maze, maze_bfs, maze_dfs


class MazeTest(unittest.TestCase):
    def test_maze_path(self):
        for seed in range(5):
            maze = generate_maze(15, seed)
            final = list(maze_bfs(maze))[-1]
            path = final['path']
            self.assertEqual((path[0], path[-1]), ((1, 1), (13, 13)))
            self.assertTrue(all(not maze[r][c] for r, c in path))
            self.assertTrue(all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in zip(path, path[1:])))
            dfs_path = list(maze_dfs(maze))[-1]['path']
            self.assertEqual((dfs_path[0], dfs_path[-1]), ((1, 1), (13, 13)))
            self.assertTrue(all(not maze[r][c] for r, c in dfs_path))
            self.assertLessEqual(len(path), len(dfs_path))
