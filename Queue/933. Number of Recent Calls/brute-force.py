class RecentCounter:
    def __init__(self):
        self.times = []
    def ping(self, t: int) -> int:
        self.times.append(t)
        count = 0
        for time in self.times:
            if time >= t - 3000:
                count += 1
        return count
# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)
