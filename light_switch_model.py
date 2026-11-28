class LightSwitchAgent:
    def __init__(self):
        self.location = 0  # percept: agent's position in the 2*2 grid (0..3)
        # real world: 2*2 grid as a flat list   0 1
        #                                          2 3
        self.environment = ['on', 'on', 'off', 'on']  # state of each light

        # --- internal state (the "model"): what the agent BELIEVES ---
        # None = unknown (never perceived),  'on' / 'off' = known
        self.model = [None, None, None, None]

    def interpret_input(self):
        return self.environment[self.location]  # percept of current cell

    def update_state(self, percept):
        # merge the new percept into the internal model (memory)
        self.model[self.location] = percept

    def rule_action(self, state):
        # action is chosen from the MODEL, not from the raw percept
        if state == 'on':
            print("Light", self.location, "is ON => pressing its switch")
            self.environment[self.location] = 'off'
            self.model[self.location] = 'off'
        else:
            nxt = self.next_target()
            print("Light", self.location, "is OFF => moving to cell", nxt)
            self.location = nxt

    def next_target(self):
        # use the model to skip cells already known to be off
        n = len(self.environment)
        for i in range(1, n + 1):
            c = (self.location + i) % n
            if self.model[c] != 'off':
                return c
        return (self.location + 1) % n

    # --- helpers (display and the goal test) ---
    def show_grid(self, source):
        for r in range(2):
            row = source[2 * r:2 * r + 2]
            print("   " + "  ".join(
                "[{}]"
                .format({'on': 'X', 'off': ' ', None: '?'}[c])
                for c in row))

    def show_model(self):
        print("   internal model ( ? = unknown ):")
        self.show_grid(self.model)

    def goal_reached(self):
        # the goal is decided on the MODEL: every cell known to be off
        return all(s == 'off' for s in self.model)


agent = LightSwitchAgent()
print("Initial environment:", agent.environment)
agent.show_grid(agent.environment)
agent.show_model()
print()

for _ in range(12):
    if agent.goal_reached():        # stop as soon as the model says all off
        break
    percept = agent.interpret_input()    # 1. perceive
    agent.update_state(percept)          # 2. update internal model
    state = agent.model[agent.location]  # 3. read state from the model
    agent.rule_action(state)             # 4. act
    print("      -> model:", agent.model)

print()
print("Final environment:", agent.environment)
agent.show_grid(agent.environment)
agent.show_model()
print("Goal reached:", agent.goal_reached())
