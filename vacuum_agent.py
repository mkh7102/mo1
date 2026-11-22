"""
عامل جاروبرقی واکنشی ساده (Simple Reflex Agent)
محیط: 2x2 خانه‌ای

قوانین واکنشی عامل:
  - اگر خانه کثیف است => جاروبرقی کن
  - در غیر این صورت => به خانه بعدی برو

چیدمان خانه‌ها (مختصات سطر، ستون):
  (0,0) (0,1)
  (1,0) (1,1)
"""

# وضعیت اولیه محیط: True = کثیف، False = تمیز
INITIAL_STATE = {
    (0, 0): True,
    (0, 1): False,
    (1, 0): True,
    (1, 1): True,
}

# ترتیب حرکت عامل (پیمایش سطر به سطر)
ROUTE = [(0, 0), (0, 1), (1, 1), (1, 0)]


def display(environment, agent_location):
    """نمایش وضعیت فعلی محیط و موقعیت عامل."""
    symbols = {(r, c): ("脏" if environment[(r, c)] else "✔") for r in range(2) for c in range(2)}
    symbols[agent_location] = "V"
    for r in range(2):
        row = "  ".join(f"[{symbols[(r, c)]}]" for c in range(2))
        print(row)
    print()


def run():
    environment = INITIAL_STATE.copy()
    agent_location = ROUTE[0]
    actions = 0

    print("وضعیت اولیه محیط (V = جاروبرقی، X = کثیف، - = تمیز):")
    display(environment, agent_location)

    for location in ROUTE:
        agent_location = location
        actions += 1

        # قانون واکنشی: اگر کثیف است، جاروبرقی کن
        if environment[agent_location]:
            environment[agent_location] = False
            print(f"مرحله {actions}: عامل در {agent_location} => جاروبرقی کرد!")
        else:
            print(f"مرحله {actions}: عامل در {agent_location} => تمیز بود، حرکت کرد.")

        display(environment, agent_location)

    dirty_left = sum(environment.values())
    print(f"تعداد کل اقدام‌ها: {actions}")
    print(f"خانه‌های باقی‌مانده کثیف: {dirty_left}")
    if dirty_all_clean(environment):
        print("تمام خانه‌ها تمیز شدند ✔")


def dirty_all_clean(environment):
    return not any(environment.values())


if __name__ == "__main__":
    run()
