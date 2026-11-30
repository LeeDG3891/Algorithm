N = int(input())
moves = [tuple(input().split()) for _ in range(N)]
dir = [move[0] for move in moves]
dist = [int(move[1]) for move in moves]

x, y = 0, 0
time = 0

for i in range(N):
    for j in range(dist[i]):
        if dir[i] == 'N':
            y += 1
        elif dir[i] == 'S':
            y -= 1
        elif dir[i] == 'E':
            x += 1
        elif dir[i] == 'W':
            x -= 1

        time += 1

        if x == 0 and y == 0:
            print(time)
            exit()

print(-1)