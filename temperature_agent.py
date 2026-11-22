class TemperatureAgent:
    def __init__(self):
        self.location = 0                     # percept (house 1 or 2)
        self.environment = [17.0, 24.0]       # damaye avaliye do khaane
        self.target = 22.0                    # damaye hadaf (asayesh)
        self.deadband = 1.0                   # baze morde: 21..23
        self.heat = 1.5                       # ghodrate boghari
        self.cool = 1.5                       # ghodrate kooler
        self.outside = 10.0                   # damaye havaye beroon (dare)
        self.loss = 0.05                      # zaribe tabadel-e hararat

    def interpret_input(self):
        return self.environment[self.location]  # state

    def rule_action(self, state):
        i = self.location                       # haman khaane-i ke shenakhte shod
        low = self.target - self.deadband
        high = self.target + self.deadband

        if state < low:
            print("Heating house", i + 1)
            self.environment[i] += self.heat
        elif state > high:
            print("Cooling house", i + 1)
            self.environment[i] -= self.cool
        else:
            print("Temperature OK for house", i + 1)
            # vaghti dama shod, agent miravad be khaane-e badi
            self.location = (self.location + 1) % len(self.environment)

        # har gham: tabadel-e hararat ba havaye beroon (baraye haman khaane)
        self.environment[i] += self.loss * (self.outside - self.environment[i])

    def goal_reached(self):
        low = self.target - self.deadband
        high = self.target + self.deadband
        return all(low <= t <= high for t in self.environment)


agent = TemperatureAgent()
print("Initial environment:", agent.environment)

for step in range(1, 16):
    state = agent.interpret_input()
    agent.rule_action(state)
    if agent.goal_reached():
        print("Goal reached at step", step)
        break

print("Final environment:", [round(t, 2) for t in agent.environment])
