import random
import math
import copy


def seatKnights(n, friends):
    # inputs: n: number of knights, friends[][]: 2D array
    # if friends[c][k] == 1, then knights c and k are friends
    # Output: seating[], the value of seating[c] tells which knight is sitting at chair c
    dp = [[0, {0}, [0]]]
    seen = {(0, frozenset({0}))}
    i = 0
    while dp:
        curr = dp.pop()
        for knight in range(1, n):
            if knight not in curr[1] and friends[curr[0]][knight]:
                if (knight, frozenset(curr[1] | {knight})) not in seen:
                    temp = [knight, copy.copy(curr[1]), copy.copy(curr[2])]
                    temp[1].add(knight)
                    temp[2].append(knight)
                    dp.append(temp)
                    seen.add((temp[0], frozenset(temp[1])))
                    if friends[temp[0]][0] and len(temp[1]) == n:
                        return temp[2]

# Function that randomizes friends list
def generate_friends(n):
    adj = [[0] * n for _ in range(n)]
    min_friends = math.ceil(n / 2)

    for u in range(n):
        needed = min_friends - sum(adj[u])
        if needed <= 0:
            continue

        non_friends = [v for v in range(n) if v != u and adj[u][v] == 0]
        under_quota = [v for v in non_friends if sum(adj[v]) < min_friends]
        at_quota = [v for v in non_friends if sum(adj[v]) >= min_friends]

        random.shuffle(under_quota)
        random.shuffle(at_quota)
        chosen = (under_quota + at_quota)[:needed]

        for v in chosen:
            adj[u][v] = 1
            adj[v][u] = 1

    return adj


def check_seatings(friends_list, seatings, n):
    if len(seatings) != n:
        return False
    if set(seatings) != set(range(n)):
        return False
    for i in range(n):
        if not friends_list[seatings[i]][seatings[(i + 1) % n]]:
            return False
    return True


friend_list_1 = generate_friends(7)
print("Friends list:")
for row in friend_list_1:
    print(row)
seatings_1 = seatKnights(7, friend_list_1)
print("Seatings:")
print(seatings_1)
print("Passes test 1" if check_seatings(friend_list_1, seatings_1, 7) else "Fails test 1")

friend_list_2 = generate_friends(13)
print("Friends list:")
for row in friend_list_2:
    print(row)
print("Seatings:")
seatings_2 = seatKnights(13, friend_list_2)
print(seatings_2)
print("Passes test 2" if check_seatings(friend_list_2, seatings_2, 13) else "Fails test 2")

friend_list_3 = generate_friends(20)
print("Friends list:")
for row in friend_list_3:
    print(row)
seatings_3 = seatKnights(20, friend_list_3)
print("Seatings:")
print(seatings_3)
print("Passes test 3" if check_seatings(friend_list_3, seatings_3, 20) else "Fails test 3")
