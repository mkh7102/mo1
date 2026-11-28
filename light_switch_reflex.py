class LightSwitchAgent:
    def __init__(self):
        self.location = 0  # percept: agent's position in the 2*2 grid (0..3)
        # 2*2 grid as a flat list:  0 1
        #                          2 3
        self.environment = ['on', 'on', 'off', 'on']  # state of each light

    def interpret_input(self):
        return self.environment[self.location]  # state of current cell

    def rule_action(self, state):
        if state == 'on':
            print("Light", self.location, "is ON => pressing its switch")
            self.environment[self.location] = 'off'
        else:
            print("Light", self.location, "is OFF => moving to the next cell")
            self.location = (self.location + 1) % len(self.environment)

    # --- helpers (display and the goal test) ---
    def show_grid(self):
        for r in range(2):
            row = self.environment[2 * r:2 * r + 2]
            print("   " + "  ".join("[X]" if c == 'on' else "[ ]" for c in row))

    def goal_reached(self):
        return all(c == 'off' for c in self.environment)


agent = LightSwitchAgent()
print("Initial environment:", agent.environment)
agent.show_grid()
print()

for _ in range(7):
    if agent.goal_reached():   # stop as soon as every light is off
        break
    state = agent.interpret_input()
    agent.rule_action(state)

print()
print("Final environment:", agent.environment)
agent.show_grid()
print("Agent position:", agent.location)
print("Goal reached:", agent.goal_reached())
