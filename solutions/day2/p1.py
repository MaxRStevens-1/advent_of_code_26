import math

path: str = "puzzles/day2/"
input_file: str = "input_1.txt"
waypoints = "roygbvroygbv"

waypoint_map = {"r": "o", "o": "y", "y": "g", "g": "b", "b": "v", "v": "r"}

def distance_to_next_element(current_element: str, next_element: str) -> int:
    current_element = waypoint_map[current_element]
    first_pos = waypoints.find(current_element)
    
    
    next_pos = waypoints[first_pos:].find(next_element)
    
    print (next_pos)
    print (waypoints[first_pos:])
    

    
    return next_pos+1


def main():
    print("Running directly")
    
    example = open(path + input_file, "r")
    
    distance = 0
    
    for line in example:
        current_element = "r"
        for char in line:
            if char.strip() == "":
                continue
            print (f" current element: {current_element}, next element {char}")
            distance += distance_to_next_element(current_element, char)
            current_element = char
    print (f"distance is: {distance}")
    
if __name__ == "__main__":
    main()