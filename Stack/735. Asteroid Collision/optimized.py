class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []
        for ast in asteroids:
            destroyed = False
            while stack and stack[-1] > 0 and ast < 0:
                if stack[-1] < -ast:
                    stack.pop()
                elif stack[-1] > -ast:
                    destroyed = True
                    break
                else:
                    stack.pop()
                    destroyed = True
                    break
            if not destroyed:
                stack.append(ast)
        return stack
