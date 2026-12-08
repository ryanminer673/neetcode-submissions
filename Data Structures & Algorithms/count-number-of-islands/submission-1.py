class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        def flood_island(row, col):
            queue = deque()

            queue.append((row,col))

            while queue:
                i, j = queue.popleft()
                
                if i > 0 and grid[i-1][j] == '1':
                    grid[i-1][j] = '0'
                    queue.append((i-1, j))

                if i < len(grid)-1 and grid[i+1][j] == '1':
                    grid[i+1][j] = '0'
                    queue.append((i+1, j))
                if j > 0 and grid[i][j-1] == '1':
                    grid[i][j-1] = '0'
                    queue.append((i, j-1))
                if j < len(grid[i])-1 and grid[i][j+1] == '1':
                    grid[i][j+1] = '0'
                    queue.append((i, j+1))
            
                
        
        num_islands = 0

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == '1':
                    flood_island(i, j)
                    num_islands += 1

        return num_islands