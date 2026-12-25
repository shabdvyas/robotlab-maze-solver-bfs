from collections import deque
MAZE=["S....#....","####.#.##.","#........#","########.#","#........#","#.########","#........#","#######.##","#.........","#########G"]
def solve():
    start=goal=None
    for r,row in enumerate(MAZE):
        for c,ch in enumerate(row):
            if ch=="S": start=(r,c)
            if ch=="G": goal=(r,c)
    q=deque([start]); came={start:None}
    while q:
        r,c=q.popleft()
        if (r,c)==goal: break
        for dr,dc in ((-1,0),(1,0),(0,-1),(0,1)):
            nr,nc=r+dr,c+dc
            if 0<=nr<len(MAZE) and 0<=nc<len(MAZE[0]) and MAZE[nr][nc]!="#" and (nr,nc) not in came:
                came[(nr,nc)]=(r,c); q.append((nr,nc))
    path=[]; cur=goal
    while cur is not None: path.append(cur); cur=came.get(cur)
    return path[::-1],len(came)
def main():
    path,explored=solve(); marks=set(path)
    for r,row in enumerate(MAZE):
        print("".join("*" if (r,c) in marks and ch not in "SG" else ch for c,ch in enumerate(row)))
    print(f"Shortest path: {len(path)-1} steps | cells explored by BFS: {explored}")
if __name__=="__main__": main()
