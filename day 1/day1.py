def main ():
    res = 1
    map = {}

    with open("day1Input.txt", "r", encoding="utf-8") as file:
        for num in file:
            num = num[:-1]
            if num in map:
                map[num] += 1
            else:
                map[num] = 1
        values = sorted(map, key=map.get)[:3]
    print(values)

    for i in values:
       res = res * int(i)

    print(res)

if __name__ == "__main__":
    main()