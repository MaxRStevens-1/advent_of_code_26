import math

path: str = "puzzles/day1/"
input_file: str = "input_1.txt"

def main():
    print("Running directly")
    
    example = open(path + input_file, "r")
    
    count_map: dict[str, int] = {}
    
    for line in example:
        line = line.strip()
        if line in count_map:
            count_map[line] = count_map[line] + 1
        else:
            count_map[line] = 1
    test = sorted(count_map.items(), key=lambda count: count[1], reverse=True)
    # print (test[0:3])
    result = int(test[0][0]) * int(test[1][0]) * int(test[2][0])
    print (f"The result is: {result}")
    

if __name__ == "__main__":
    main()