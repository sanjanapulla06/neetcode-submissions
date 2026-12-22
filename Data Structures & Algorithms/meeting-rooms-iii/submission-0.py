import heapq

class Solution:
    def mostBooked(self, n, meetings):
        meetings.sort()

        available = list(range(n))
        heapq.heapify(available)

        busy = []
        count = [0] * n

        for start, end in meetings:
            duration = end - start

            while busy and busy[0][0] <= start:
                finish, room = heapq.heappop(busy)
                heapq.heappush(available, room)

            if available:
                room = heapq.heappop(available)
                finish = end
            else:
                finish, room = heapq.heappop(busy)
                finish += duration

            count[room] += 1
            heapq.heappush(busy, (finish, room))

        return count.index(max(count))