import math

path: str = "puzzles/day2/"
input_file: str = "input_1.txt"
waypoints = "roygbvroygbv"

waypoint_map = {"r": "o", "o": "y", "y": "g", "g": "b", "b": "v", "v": "r"}

waypoints_list: list[str] = ["r", "o", "y", "g", "b", "v"] 

def distance_to_next_element(current_element: str, next_element: str) -> int:
    current_element = waypoint_map[current_element]
    first_pos = waypoints.find(current_element)
    
    
    next_pos = waypoints[first_pos:].find(next_element)
    
    # print (next_pos)
    # print (waypoints[first_pos:])
    

    
    return next_pos+1

def should_not_continue(all_instructions: dict[str, int]):
    return len([x for x in all_instructions.values() if x == 0]) >= 6

def main():
    print("Running directly")
    
    example = open(path + input_file, "r")
    
    distance = 0
    
    # so fairly easy solution here
    # make this a map instead, w/ the count of each element as the key
    # check all keys in set w/ > 0 count
    # chose largest # value, and decrement
    
    all_instructions_map: dict[str, int] = {}
    
    for line in example:
        for char in line:
            if char.strip() == "":
                continue
            if char in all_instructions_map:
                all_instructions_map[char] = all_instructions_map[char] + 1
            else:
                all_instructions_map[char] = 1

    for waypoint in waypoints_list:
        if waypoint not in all_instructions_map:
            all_instructions_map[waypoint] = 0
    
    print (f"map starts as: {all_instructions_map}")
    # techincally, I shouldn't be checking waypoints that are already 0
    # but who cares, this should finish fast enough
    current_element = "r"
    
    while not should_not_continue(all_instructions_map):
        # print (f"the map looks like: {all_instructions_map}")
        largest_value = 0
        best_waypoint = ""
        for waypoint in waypoints_list:
            distance_to_next = distance_to_next_element(current_element, waypoint)
            if distance_to_next > largest_value and all_instructions_map[waypoint] != 0:
                largest_value = distance_to_next
                best_waypoint = waypoint
        current_element = best_waypoint
        distance += largest_value
        # print (f"found best element as: {best_waypoint} with distance of {largest_value}")
        all_instructions_map[best_waypoint] = all_instructions_map[best_waypoint] - 1

    print (f"distance is: {distance}")
    
if __name__ == "__main__":
    main()