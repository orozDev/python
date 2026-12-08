s = 'abcdadadadadadada'


memory, left, res = {}, 0, 0

print(memory)

for right, cur_char in enumerate(s):

    if memory.get(cur_char) is not None:
        memory[cur_char] += 1
    else:
        memory[cur_char] = 1

    if right - left == 4:
        left_char = s[left]

        memory[left_char] -= 1

        if memory[left_char] == 0:
            del memory[left_char]
        left += 1

    if len(memory) == 4:
        res += 1

print(res)