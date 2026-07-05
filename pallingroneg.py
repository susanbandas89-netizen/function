def pal(stringed):
    lp = 0
    rp = len(stringed) -1

    while rp >= lp:
        if not stringed[lp] == stringed[rp]:
            return False
        lp += 1
        rp -= 1
    return True

print('is this a pallingrong')
print(pal('civic'))