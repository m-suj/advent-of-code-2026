

# with open("input.txt") as file:
#     waypoints = {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
#     pos = 6
#     dist = 0
#     line = file.readline()
#     line = sorted(line, reverse=True, key=lambda c: waypoints[c])
#     print(line)
#     for w in line:
#         p = waypoints[w]
#         if p <= pos:
#             dist += 6
#         dist += p - pos
#         pos = p
    
#     print(dist)
waypoints = {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
for i in waypoints:
    print(i)
waypoints.get