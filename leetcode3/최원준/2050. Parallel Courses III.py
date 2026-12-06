class Solution:
    def minimumTime(self, n: int, relations: list[list[int]], time: list[int]) -> int:
        unlock_map = defaultdict(set)
        required_map = defaultdict(set)
        

        for pre, post in relations:
            unlock_map[pre].add(post)
            required_map[post].add(pre)
        
        min_heap = [] # finih_time, node, start_time
        
        for node in range(1, n+1):
            if node in required_map:
                continue
            heapq.heappush(min_heap, (time[node-1], node))

        curr_time = 0
        while min_heap:
            finish_time, node = heapq.heappop(min_heap)
            curr_time = finish_time

            unlock_nodes = unlock_map[node]
            for unlock_node in unlock_nodes:
                required_map[unlock_node].remove(node)
                if len(required_map[unlock_node]) == 0:
                    heapq.heappush(min_heap, (time[unlock_node-1] + curr_time, unlock_node))

        return curr_time


                
        
        
