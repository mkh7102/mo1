# -*- coding: utf-8 -*-
"""
Simple Reflex Agent - Two-House Temperature Control
====================================================
Agent type : Simple Reflex Agent (no memory, condition-action rules only)
Environment: 2 houses, initial temperatures 17 C and 24 C
Goal       : Bring both houses into the comfort band around TARGET (22 C)
"""

# ----------------------------------------------------------------------
# Agent parameters
# ----------------------------------------------------------------------
TARGET = 22.0        # دمای هدف (آسایش)
DEADBAND = 1.0       # بازه مرده: 21 <= T <= 23 قابل قبول است

# ----------------------------------------------------------------------
# Environment parameters
# ----------------------------------------------------------------------
T_OUTSIDE = 10.0     # دمای هوای بیرون (دره)
HEAT_POWER = 1.5     # قدرت بخاری  (درجه در هر گام)
COOL_POWER = 1.5     # قدرت کولر    (درجه در هر گام)
LOSS_COEF = 0.05     # ضریب تبادل حرارت با هوای بیرون
MAX_STEPS = 40       # سقف تعداد گام ها


class TwoHousesEnvironment:
    """محيط دو خانه: نگهداري دما و اعمال اكشن هاي عامل"""

    def __init__(self, t1=17.0, t2=24.0, t_out=T_OUTSIDE):
        self.temps = [float(t1), float(t2)]   # دماي دو خانه
        self.t_out = t_out                    # دماي هواي بيرون
        self.actions = ["OFF", "OFF"]         # وضعيت فعلي بخاري/کولر هر خانه

    def percept(self):
        """ادراک عامل: فقط دمای فعلی هر خانه (بدون حافظه از گذشته)"""
        return tuple(self.temps)

    def apply(self, actions):
        """اعمال اکشن های عامل روی محیط"""
        self.actions = list(actions)

    def update(self):
        """تکامل محیط: تغییر دما بر اثر بخاری/کولر و تبادل با هوای بیرون"""
        for i in range(2):
            delta = 0.0
            if self.actions[i] == "HEAT":
                delta += HEAT_POWER
            elif self.actions[i] == "COOL":
                delta -= COOL_POWER
            # تبادل حرارتی ساده با هواي دره
            delta += LOSS_COEF * (self.t_out - self.temps[i])
            self.temps[i] += delta


class SimpleReflexAgent:
    """
    عامل واکنشی ساده: قوانین IF-THEN بدون حافظه
    تصمیم فقط بر اساس ادراک لحظه ای (دمای فعلی) گرفته می شود.
    """

    def __init__(self, target=TARGET, deadband=DEADBAND):
        self.target = target
        self.low = target - deadband      # 21
        self.high = target + deadband     # 23
        # قوانين شرط-اقدام (condition-action rules) به ترتیب اولویت
        self.rules = [
            ("IF T < low ", lambda t: t < self.low,  "HEAT"),
            ("IF T > high", lambda t: t > self.high, "COOL"),
            ("IF else     ", lambda t: True,         "OFF"),
        ]

    def decide(self, percept):
        """تطبیق ادراک با قوانین و بازگرداندن اکشن برای هر خانه"""
        actions = []
        for temp in percept:
            for _name, condition, action in self.rules:
                if condition(temp):        # اولین قانونی که شرطش برقرار است
                    actions.append(action)
                    break
        return actions

    def goal_reached(self, percept):
        """آزمون هدف: هر دو خانه داخل بازه آسایش باشند"""
        return all(self.low <= t <= self.high for t in percept)


def run():
    env = TwoHousesEnvironment(t1=17.0, t2=24.0)
    agent = SimpleReflexAgent()

    print("=" * 66)
    print(" Simple Reflex Agent - Two-House Temperature Control")
    print("=" * 66)
    print(f" Initial : House1 = {env.temps[0]:5.1f} C , House2 = {env.temps[1]:5.1f} C")
    print(f" Goal    : both houses inside [{agent.low:.0f} .. {agent.high:.0f}] C "
          f"(target {agent.target:.0f} C)")
    print("-" * 66)
    print(f"{'step':>4} | {'T1':>6} {'act1':>5} | {'T2':>6} {'act2':>5} | {'goal':>5}")
    print("-" * 66)

    for step in range(MAX_STEPS + 1):
        percept = env.percept()                     # 1-2) دریافت ادراک
        actions = agent.decide(percept)             # 3-4) تطبیق قانون و انتخاب اکشن
        goal = agent.goal_reached(percept)          # 7)   آزمون توقف

        print(f"{step:>4} | {percept[0]:>6.2f} {actions[0]:>5} | "
              f"{percept[1]:>6.2f} {actions[1]:>5} | {'YES' if goal else '-':>5}")

        if goal:
            print("-" * 66)
            print(f" GOAL REACHED after {step} step(s).")
            print(f" Final temperatures: House1 = {percept[0]:.2f} C , "
                  f"House2 = {percept[1]:.2f} C")
            print("=" * 66)
            return

        env.apply(actions)                          # 5) اعمال اکشن
        env.update()                                # 6) تکامل محیط

    print("-" * 66)
    print(" Max steps reached - goal NOT achieved.")
    print(f" Final temperatures: House1 = {env.temps[0]:.2f} C , "
          f"House2 = {env.temps[1]:.2f} C")
    print("=" * 66)


if __name__ == "__main__":
    run()
