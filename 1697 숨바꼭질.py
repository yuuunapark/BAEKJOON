from collections import deque

n, k = map(int, input().split())
queue = deque()
queue.append(n)
visited =[0]*100001

def bfs():    
    while queue:
        x = queue.popleft() # 탐색할 좌표 출력
        
        if x==k:
            print(visited[x])
            break
            
        for nx in (x-1, x+1, 2*x):
            if 0 <= nx <= 100000 and visited[nx]==0:
                visited[nx] = visited[x] + 1
                queue.append(nx)

bfs()
