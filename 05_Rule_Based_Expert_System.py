# Practical 5: Rule-Based Expert System
# Educational example only; not a medical diagnosis.

RULES = [
    {"id":"R1", "all":["high_fever","body_pain","sudden_start"], "none":[],
     "level":"clinic", "advice":"Possible flu-like illness. Rest and visit the campus clinic."},
    {"id":"R2", "all":["runny_nose","sneezing"], "none":["high_fever"],
     "level":"self-care", "advice":"Cold-like symptoms. Rest and drink warm fluids."},
    {"id":"R4", "all":["breathless","chest_pain"], "none":[],
     "level":"emergency", "advice":"Seek emergency medical help immediately."},
    {"id":"R5", "all":["headache","long_screen"], "none":["high_fever"],
     "level":"self-care", "advice":"Take a screen break, drink water and rest your eyes."}
]

def infer(facts):
    facts = set(facts); fired = []
    for rule in RULES:
        if set(rule["all"]).issubset(facts) and not set(rule["none"]).intersection(facts):
            fired.append(rule)
    if not fired:
        return "unknown", "No rule matched. Ask a qualified professional.", []
    order = {"emergency":0, "clinic":1, "self-care":2}
    fired.sort(key=lambda r: order[r["level"]])
    return fired[0]["level"], fired[0]["advice"], [r["id"] for r in fired]

def show_case(name, facts):
    level, advice, ids = infer(facts)
    print("\n", name, "| facts:", ", ".join(facts))
    print("Level:", level)
    print("Advice:", advice)
    print("Rules fired:", ", ".join(ids) if ids else "None")
    print("Classroom demonstration only; not medical advice.")

if __name__ == "__main__":
    print("PRACTICAL 5 | Rule-Based Expert System")
    show_case("Case 1", ["runny_nose", "sneezing"])
    show_case("Case 2", ["high_fever", "body_pain", "sudden_start"])
    show_case("Case 3", ["breathless", "chest_pain"])
# Practical 5: Rule-Based Expert System
# Educational example only; not a medical diagnosis.

RULES = [
    {"id":"R1", "all":["high_fever","body_pain","sudden_start"], "none":[],
     "level":"clinic", "advice":"Possible flu-like illness. Rest and visit the campus clinic."},
    {"id":"R2", "all":["runny_nose","sneezing"], "none":["high_fever"],
     "level":"self-care", "advice":"Cold-like symptoms. Rest and drink warm fluids."},
    {"id":"R4", "all":["breathless","chest_pain"], "none":[],
     "level":"emergency", "advice":"Seek emergency medical help immediately."},
    {"id":"R5", "all":["headache","long_screen"], "none":["high_fever"],
     "level":"self-care", "advice":"Take a screen break, drink water and rest your eyes."}
]

def infer(facts):
    facts = set(facts); fired = []
    for rule in RULES:
        if set(rule["all"]).issubset(facts) and not set(rule["none"]).intersection(facts):
            fired.append(rule)
    if not fired:
        return "unknown", "No rule matched. Ask a qualified professional.", []
    order = {"emergency":0, "clinic":1, "self-care":2}
    fired.sort(key=lambda r: order[r["level"]])
    return fired[0]["level"], fired[0]["advice"], [r["id"] for r in fired]

def show_case(name, facts):
    level, advice, ids = infer(facts)
    print("\n", name, "| facts:", ", ".join(facts))
    print("Level:", level)
    print("Advice:", advice)
    print("Rules fired:", ", ".join(ids) if ids else "None")
    print("Classroom demonstration only; not medical advice.")

if __name__ == "__main__":
    print("PRACTICAL 5 | Rule-Based Expert System")
    show_case("Case 1", ["runny_nose", "sneezing"])
    show_case("Case 2", ["high_fever", "body_pain", "sudden_start"])
    show_case("Case 3", ["breathless", "chest_pain"])
