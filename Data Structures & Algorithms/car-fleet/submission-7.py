class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        fleet_stack = []

        # [[4,2], [1,2], [0,1], [7,1]]

        for i in range(len(position)):
            fleet_stack.append([position[i], speed[i]])
        
        fleet_stack.sort()
        # [[0,1], [1,2],                [4,2],              [7,1]]
        #   10       (10-1)/2= 4.5       (10 - 4) / 2 == 3, (10 - 7) / 1 == 3
        final = []
        speed_so_far = float("inf")
        
        while fleet_stack:
            position, speed = fleet_stack.pop()
            time_takes = (target - position)/speed 

            # second_car_position = fleet_stack[-1][0]
            # second_car_speed = fleet_stack[-1][1]
            # second_time_takes = (target - second_car_position) / second_car_speed
            while fleet_stack and (target - fleet_stack[-1][0]) / fleet_stack[-1][1] <= time_takes:
                fleet_stack.pop()
                
            
            final.append([position, speed])
        
        return len(final)