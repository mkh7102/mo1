class VacuumAgent:
    def __init__(self):
        self.location = 0  # percept: agent's position in the 2*2 grid (0..3)
        # real world: 2*2 grid as a flat list   0 1
        #                                          2 3
        self.environment = ['dirty', 'clean', 'dirty', 'dirty']

        # --- internal state (the "model"): what the agent BELIEVES ---
        # None = unknown (never perceived),  'dirty' / 'clean' = known
        self.model = [None, None, None, None]

    def interpret_input(self):
        return self.environment[self.location]  # percept of current cell

    def update_state(self, percept):
        # merge the new percept into the internal model (memory)
        self.model[self.location] = percept

    def rule_action(self, state):
        # action is chosen from the MODEL, not from the raw percept
        if state == 'dirty':
            print("Cell", self.location, "is dirty => cleaning it")
            self.environment[self.location] = 'clean'
            self.model[self.location] = 'clean'
        else:
            nxt = self.next_target()
            print("Cell", self.location, "is", state, "=> moving to cell", nxt)
            self.location = nxt

    def next_target(self):
        # use the model to skip cells already known to be clean
        n = len(self.environment)
        for i in range(1, n + 1):
            c = (self.location + i) % n
            if self.model[c] != 'clean':
                return c
        return (self.location + 1) % n

    # --- helpers (display and the goal test) ---
    def show_grid(self):
        for r in range(2):
            row = self.environment[2 * r:2 * r + 2]
            print("   " + "  ".join("[D]" if c == 'dirty' else "[C]" for c in row))

    def show_model(self):
        known = {None: "?", 'dirty': "D", 'clean': "C"}
        print("   internal model ( ? = unknown ):")
        for r in range(2):
            row = self.model[2 * r:2 * r + 2]
            print("   " + "  ".join("[{}]".format(known[c]) for c in row))

    def goal_reached(self):
        # the goal is decided on the MODEL: every cell known to be clean
        return all(s == 'clean' for s in self.model)


agent = VacuumAgent()
print("Initial environment:", agent.environment)
agent.show_grid()
agent.show_model()
print()

for _ in range(12):
    if agent.goal_reached():     # stop as soon as the model says all clean
        break
    percept = agent.interpret_input()   # 1. perceive
    agent.update_state(percept)         # 2. update internal model
    state = agent.model[agent.location] # 3. read state from the model
    agent.rule_action(state)            # 4. act

print()
print("Final environment:", agent.environment)
agent.show_grid()
agent.show_model()
print("Goal reached:", agent.goal_reached())
