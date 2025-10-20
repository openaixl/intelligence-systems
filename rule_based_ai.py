# rule_based_ai.py
# Simple rule-based reasoning system

facts = {"weather": "sunny", "temperature": "hot"}

rules = [
    ("weather == 'sunny' and temperature == 'hot'", "Wear sunglasses 😎"),
    ("weather == 'rainy' and temperature == 'cold'", "Take a raincoat ☔"),
    ("weather == 'cloudy'", "Maybe bring a jacket 🧥")
]

def reason(facts, rules):
    for cond, action in rules:
        if eval(cond, {}, facts):
            print("AI Suggestion:", action)

reason(facts, rules)
