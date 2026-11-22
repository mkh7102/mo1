import math


class TSPAgent:
    """Goal-based agent for the Traveling Salesman Problem (TSP)
    Start from one node, visit ALL nodes, then return to the first node."""

    def __init__(self, start, cities):
        self.position = start
        self.start = start
        self.cities = cities                       # {name: (x, y)}
        self.goal = "visit all cities and return to " + start
        # state (baad az percept negahdari mishavad - hazine darad)
        self.visited = [start]
        self.path = [start]
        self.total_distance = 0.0

    def perceive(self):
        return self.position

    def distance(self, a, b):
        x1, y1 = self.cities[a]
        x2, y2 = self.cities[b]
        return math.hypot(x1 - x2, y1 - y2)

    def remaining(self):
        # gure-haye na-rafte shode
        return [c for c in self.cities if c not in self.visited]

    def act(self):
        # 1) hame-ye gure-ha raftand? -> zir-hadaf: bazgasht be shoru
        if not self.remaining():
            if self.position == self.start:
                return "Finish"                    # hadaf naei moshakhas shod
            return "Return"                        # zir-hadaf: bazgasht be gure-ye aval

        # 2) entekhabe aksionei ke be hadaf nazdik-tar mikonad:
        #    nartarin gure-ye na-rafte (heuristic nearest-neighbour)
        target = min(self.remaining(),
                     key=lambda c: self.distance(self.position, c))
        return "GoTo " + target

    def update_position(self, action):
        if action == "Finish":
            return
        if action == "Return":
            target = self.start                    # bazgasht be gure-ye aval
        else:
            target = action.split(" ", 1)[1]       # "GoTo B" -> "B"

        self.total_distance += self.distance(self.position, target)
        self.position = target
        self.path.append(target)
        if target not in self.visited:
            self.visited.append(target)


# cities: name -> (x, y)
cities = {
    "A": (0, 0),
    "B": (2, 4),
    "C": (5, 5),
    "D": (9, 4),
    "E": (6, 0),
}

agent = TSPAgent(start="A", cities=cities)

print("Goal :", agent.goal)
print("Start:", agent.perceive())
print("-" * 45)

while True:
    percept = agent.perceive()
    action = agent.act()
    print(f"Position: {percept}, Action: {action}")
    if action == "Finish":
        break
    agent.update_position(action)

print("-" * 45)
print("Path          :", " -> ".join(agent.path))
print("Visited nodes :", agent.visited)
print("All visited   :", len(agent.visited) == len(cities))
print("Total distance:", round(agent.total_distance, 3))
