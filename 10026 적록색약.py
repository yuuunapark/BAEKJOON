import sys
import copy
sys.setrecursionlimit(10**6)
input = sys.stdin.readline


# 1. input 입력받기
n = int(input())

grid1 = [] # 색약이 아닌 사람용 그리드
grid2 = [] # 색약인 사람용 그리드

for i in range(n):
    grid1.append(list(input().strip()))

grid2 = copy.deepcopy(grid1)
    
    
# 2. 방문 배열 준비
visited1 = [[0]*n for i in range(n)] # 방문을 기록할 리스트 
visited2 = [[0]*n for i in range(n)] # 방문을 기록할 리스트

dx = [0,0,-1,1]
dy = [1,-1,0,0]
                           

# 3. 적록 색약인 사람이 봤을 때 보이는 모습으로 변경 grid2
for y in range(n):
    for x in range(n):
        if grid2[y][x] == "G":
                grid2[y][x] = "R"

                
# 4. dfs 함수
def dfs(x, y, grid, visited, color):
    if x < 0 or x >=n or y < 0 or y >=n:
        return 
    
    if visited[y][x] ==0 and grid[y][x] == color:
        visited[y][x] = 1
        for i in range(4): # 인접한 곳 모두 방문처리
            nx = x + dx[i]
            ny = y + dy[i]
            dfs(nx, ny, grid, visited, color) 

            
# 5. main
area1 = 0
area2 = 0

# 5-1. 색약이 아닌사람(grid1)의 구역 계산
for y in range(n):
    for x in range(n):
        # 색약 아닌 사람이 봤을 때 구역의 개수
        if visited1[y][x] == 0:
            color = grid1[y][x]
            dfs(x, y, grid1, visited1, color)
            area1 += 1 # 구역 개수 추가
                
# 5-2. 색약인 사람(grid2)이 봤을 때 구역의 개수
for y in range(n):
    for x in range(n):
        if visited2[y][x] == 0:
            color = grid2[y][x]
            dfs(x, y, grid2, visited2, color)
            area2 += 1

# 6. 출력                
print(area1, area2)
