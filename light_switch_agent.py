# -*- coding: utf-8 -*-
"""
عامل واکنشی ساده (Simple Reflex Agent) براي مسئله كليد روشنايي در شبكه 2*2

هدف عامل: خاموش كردن همه خانه هاي روشنه.
منطق: فقط بر اساس درك لحظه اي (بدون حافظه) و قوانين اگر-آنگاه.
"""

import random

GRID = 2          # ابعاد شبكه 2*2
MAX_STEPS = 20    # سقف امن براي جلوگيري از حلقه بي نهايت


class Environment:
    """محيط: شبكه 2*2 كه هر خانه يك چراغ و يك كليد دارد."""

    def __init__(self, initial=None):
        # True  يعني چراغ روشن است /  False يعني خاموش
        if initial is None:
            self.lights = [[bool(random.getrandbits(1)) for _ in range(GRID)]
                           for _ in range(GRID)]
        else:
            self.lights = [row[:] for row in initial]   # كپي، نه ارجاع
        self.steps = 0

    def percept(self):
        """درك محيط: فقط وضعيت فعلي چراغ ها (عكسي از محيط)."""
        return [row[:] for row in self.lights]

    def apply(self, action):
        """اجراي عمل: زدن كليد يك خانه، چراغ همان خانه را معكوس مي كند."""
        self.steps += 1
        if action is None:            # عمل بي اثر
            return
        r, c = action
        self.lights[r][c] = not self.lights[r][c]

    def goal_reached(self):
        """شرط توقف: هيچ خانه اي روشنه نباشد."""
        return all(not cell for row in self.lights for cell in row)

    def show(self, title=""):
        """نمايش گرافيكي شبكه:  [X] = روشنه   [ ] = خاموش"""
        if title:
            print(title)
        for row in self.lights:
            print("   " + "  ".join("[X]" if cell else "[ ]" for cell in row))
        print()


class SimpleReflexAgent:
    """
    عامل واكنشي ساده: بدون حافظه، بدون مدل داخلي.
    فقط درك لحظه اي را با قوانين اگر-آنگاه تطبيق مي دهد.
    """

    # قوانين شرط-عمل به ترتيب اولويت (برد قاعده: اولين تطبيق برنده)
    RULES = [((0, 0), "R1"), ((0, 1), "R2"), ((1, 0), "R3"), ((1, 1), "R4")]

    def action(self, percept):
        # گام 2 و 3: بررسي قوانين و انتخاب اولين عمل مناسب
        for (r, c), name in self.RULES:
            if percept[r][c]:                 # اگر خانه روشنه است...
                return (r, c), name           # ... كليد همان خانه را بزن
        return None, "R5"                     # هيچ خانه اي روشنه نيست: idle


def run(initial=None, label=""):
    env = Environment(initial)
    agent = SimpleReflexAgent()

    env.show("حالت اوليه " + label)

    while not env.goal_reached() and env.steps < MAX_STEPS:
        percept = env.percept()                      # گام 1: درك
        action, rule = agent.action(percept)         # گام 2 و 3: قانون يابي
        env.apply(action)                            # گام 4: اعمال در محيط

        if action is None:
            desc = "هيچ خانه اي روشنه نيست -> عمل بي اثر"
        else:
            desc = "زدن كليد خانه " + str(action)
        print("گام {:d}: قانون {:<3} | {:<38} | هدف برقرار: {}"
              .format(env.steps, rule, desc, env.goal_reached()))

    env.show("حالت نهايي")
    if env.goal_reached():
        print(">>> هدف محقق شد: همه خانه ها خاموش شدند در {} گام.\n"
              .format(env.steps))
    else:
        print(">>> هدف محقق نشد (سقف گام ها تمام شد).\n")
    return env.steps


if __name__ == "__main__":
    # آزمايش 1: يك مثال مشخص از پيش تعيين شده
    run(initial=[[True, True],
                 [False, True]], label="(مثال مشخص)")

    # آزمايش 2: چند اجرا با وضعيت اوليه تصادفي
    print("=" * 60)
    print("اجراهاي تصادفي:")
    total = 0
    n = 5
    for i in range(n):
        total += run(label="(تصادفي {})".format(i + 1))
    print("ميانگين تعداد گام ها در {} اجرا: {:.1f}".format(n, total / n))
