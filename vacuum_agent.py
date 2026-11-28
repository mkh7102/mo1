class VacuumAgent:
    def __init__(self):
        self.location = 0  # percept: agent's position in the 2*2 grid (0..3)
        # 2*2 grid as a flat list:  0 1
        #                          2 3
        self.environment = ['dirty', 'clean', 'dirty', 'dirty']

    def interpret_input(self):
        return self.environment[self.location]  # state

    def rule_action(self, state):
        if state == 'dirty':
            print("Cleaning cell", self.location)
            self.environment[self.location] = 'clean'
        else:
            print("Moving to the next cell")
            self.location = (self.location + 1) % len(self.environment)

    # --- helpers (same style, just for display and the goal test) ---
    def show_grid(self):
        for r in range(2):
            row = self.environment[2 * r:2 * r + 2]
            print("   " + "  ".join("[D]" if c == 'dirty' else "[C]" for c in row))

    def goal_reached(self):
        return all(c == 'clean' for c in self.environment)


agent = VacuumAgent()
print("Initial environment:", agent.environment)
agent.show_grid()
print()

for _ in range(7):
    if agent.goal_reached():   # stop as soon as every cell is clean
        break
    state = agent.interpret_input()
    agent.rule_action(state)

print()
print("Final environment:", agent.environment)
agent.show_grid()
print("Agent position:", agent.location)
print("Goal reached:", agent.goal_reached())
