"""XL161 MIDTERM: BUILD AND EXPLAIN A DELIVERY PLAN (2–4 HOURS)

Python 3; no extra packages. Both packages are carried from the start.
Run the supplied stages AFTER writing the predictions in the assignment:
    python xl161_midterm.py inspect
    python xl161_midterm.py compare
    python xl161_midterm.py trial  # after your one small edit
No arguments runs inspect. In a notebook, paste the file, then call
run_stage("inspect"), run_stage("compare"), then run_stage("trial"). Edit ONE student function after recording your prediction.
Add 6–8 substantive comment blocks labeled # STUDENT NOTE at locations you
select. Explain computational roles and connections, not just Python syntax.
One block may explain your chosen modification and prediction before editing.
Submit this annotated/modified file plus a 500–1,000-word evaluation and table.
The project uses one integrated system and one deployment recommendation.
Read the core functions first; experiment and printing support are supplied.
"""
import sys

# STUDENT NOTE 1 (representation): ACTIONS, RULES and make_mission extract features from a map.
# The map isn't used for search. The grid is stored as a list of strings so that transition() can quickly look up the symbol at a specific position.
# The start position and the targets are stored as coordinates. We also define the energy budget.
# All of the later parts are based only on these features. Walls and rough terrain are encoded in the map, but the search doesn't know about them until transition() is called.
# The reusable domain knowledge is also based on these actions and rules
ACTIONS = [("UP", -1, 0), ("RIGHT", 0, 1),
           ("DOWN", 1, 0), ("LEFT", 0, -1)]
RULES = {"floor_cost": 1, "rough_cost": 3}


def make_mission(name, rows, energy):
    """Translate map symbols into explicit task facts; rows use zero indices."""
    targets = {}
    start = None
    for r, row in enumerate(rows):
        for c, symbol in enumerate(row):
            if symbol == "S":
                start = (r, c)
            if symbol in ("A", "B"):
                targets[symbol] = (r, c)
    return {"name": name, "rows": rows, "start": start,
            "targets": targets, "energy": energy}


MISSIONS = {
    "baseline": make_mission("Junction", ["##A##", "##.##", "B.S..",
                                             "##.##", "##.##"], 8),
    "new": make_mission("Walls", ["..A..", ".##..", "..S.B",
                                    ".....", "....."], 12),
    "rough": make_mission("Rough", ["..A..", "..~..", "..S.B",
                                     ".....", "....."], 8),
    "opened": make_mission("Opened wall", ["..A..", ".#...", "..S.B",
                                            ".....", "....."], 12),
}
TRAINING = [make_mission("A nearby", [".....", "..A..", "..S.B", ".....", "....."], 8),
            make_mission("B nearby", ["..A..", ".....", ".BS..", ".....", "....."], 8)]


# STUDENT NOTE 2 (representation -> search): state_key() is used to find if two search nodes are in the same set.
# This allows you to distinguish situations where the robot is in the same position but has different energy or delivery status. 
# The location_only option allows you to ignore energy and delivery status, which can be useful for certain search strategies.
# Using a location_only key means that you can merge these different solutions. On the baseline, we are able to have a more efficient solution.
# Although a smaller key removes the number of expansions, it also removes the unnecessary planning.
# Remaining energy is also important because it is a constraint we need to optimize.
def state_key(state, location_only=False):
    """Return a hashable identifier; the comparison stage uses both settings."""
    if location_only:
        return state["position"]
    return (state["position"], state["energy"], state["delivered"])


def distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


# STUDENT NOTE 3 (constraints): transition makse sure that no rules are broken.
# It makes sure that the robot does not go outside the map, hit a wall, or run out of energy. 
# It also updates the state to reflect any deliveries made.
def transition(state, action, mission, rules):
    """Simulate a legal move; return a new state or a reason for rejection."""
    _, dr, dc = action
    r, c = state["position"][0] + dr, state["position"][1] + dc
    rows = mission["rows"]
    if not (0 <= r < len(rows) and 0 <= c < len(rows[0])):
        return None, "outside map"
    symbol = rows[r][c]
    if symbol == "#":
        return None, "wall"
    cost = rules["rough_cost"] if symbol == "~" else rules["floor_cost"]
    energy = state["energy"] - cost
    if energy < 0:
        return None, "energy"
    delivered = set(state["delivered"])
    if symbol in ("A", "B"):
        delivered.add(symbol)
    return {"position": (r, c), "energy": energy,
            "delivered": tuple(sorted(delivered))}, "legal"


# STUDENT NOTE 4 (guidance): estimate() scores a state by how far estimates the mission remaining is.
# If there is no pending delivery, it returns 0. 
# If there is one pending delivery, it returns the distance to that target. 
# If there are two pending deliveries, it uses the case to determine which target to deliver first 
# and returns the sum of the distances to both targets.
# There are two big limitations in the fact that it doesn't look at the energy already spent. 
# Also, it can't account for walls or rough terrain, which can make the estimate inaccurate.
def estimate(state, mission, case=None):
    """A hand-designed estimate or a prior case's delivery-order preference.

    Both are guidance only: actual moves still pass through transition().
    Neither version guarantees the least-energy or shortest plan.
    """
    pending = [k for k in ("A", "B") if k not in state["delivered"]]
    if not pending:
        return 0
    if case is None or len(pending) == 1:
        return min(distance(state["position"], mission["targets"][k]) for k in pending)
    first = case["first"]
    other = "B" if first == "A" else "A"
    return (distance(state["position"], mission["targets"][first])
            + distance(mission["targets"][first], mission["targets"][other]))


# STUDENT NOTE 5 (search): solve() is a breadth-first search.
# It keeps track of the states to explore, and also remembers what it's seen before to avoid revisiting states. 
# It expands nodes by applying all possible actions and checking if the resulting state is valid. If a valid state is found, it is added to the frontier for further exploration. 
# The search continues until a state is found where both targets have been delivered, or until the frontier is empty, indicating that no valid plan exists.
def solve(mission, mode="breadth", rules=None, location_only=False, case=None, trace=False, candidate=False):
    """Preserve possible futures and construct a plan; no route is supplied."""
    rules = RULES if rules is None else rules
    start = {"position": mission["start"], "energy": mission["energy"], "delivered": ()}
    frontier = [(start, [], [start])]
    seen = {state_key(start, location_only)}
    expanded = 0
    while frontier:
        if mode == "guided":
            frontier.sort(key=lambda node: (student_estimate if candidate else estimate)(node[0], mission, case))
        state, actions, history = frontier.pop(0)
        if len(state["delivered"]) == 2:
            return {"success": True, "actions": actions, "history": history, "expanded": expanded}
        expanded += 1
        if trace:
            print("EXPAND", state)
        for action in ACTIONS:
            nxt, reason = transition(state, action, mission, rules)
            if nxt is None:
                if trace:
                    print(action[0], "REJECT", reason)
                continue
            key = state_key(nxt, location_only)
            if key in seen:
                if trace:
                    print(action[0], "SKIP", nxt, "KEY", key)
                continue
            seen.add(key)
            frontier.append((nxt, actions + [action[0]], history + [nxt]))
            if trace:
                print(action[0], "PRESERVE", nxt)
    return {"success": False, "actions": [], "history": [], "expanded": expanded}


# STUDENT NOTE 6 (reusable knowledge + experience): build_experience() and retrieve() store and retrieve prior solutions to similar missions.
# build_experience() uses the solver on the training missions to store the features as well as the first delivery of each solved mission. 
# retrieve() finds the closest matching case based on the features of the current mission. 
# We check the distance to compare the features of the current mission with the stored cases, 
# returning the case with the smallest distance.
def features(mission):
    """Return the numerical description used for task comparison."""
    return tuple(distance(mission["start"], mission["targets"][k]) for k in ("A", "B"))


def build_experience():
    """Store labeled examples from solved training missions; no weights fitted."""
    cases = []
    for mission in TRAINING:
        result = solve(mission)
        first = next(s["delivered"][0] for s in result["history"] if s["delivered"])
        cases.append({"name": mission["name"], "features": features(mission), "first": first})
    return cases


def retrieve(mission, cases, candidate=False):
    """One-nearest-neighbor retrieval; first stored case wins equal scores."""
    describe = student_features if candidate else features
    f = describe(mission)
    return min(cases, key=lambda c: sum(abs(a-b) for a, b in zip(f, c["features"])))


# STUDENT CHOICE: I changed student_estimate to also include the energy that has already been spent. This allows a A*-style search to be used for the guided search. The original estimate only looked at the distance to the targets, which could lead to suboptimal paths being chosen. 
# By including the energy spent, the search can prioritize paths that are more efficient in terms of energy usage.
# The reason I chose to do this is because guided search often benefits from a more informed heuristic 
# that takes into account the cost incurred so far, leading to better overall performance in finding a valid plan.
# I also changed student_features to match the original features function, as I believe the original features are 
# sufficient for the retrieval process.
def student_estimate(state, mission, case=None):
    """Your selected priority calculation: energy spent so far + original estimate."""
    spent = mission["energy"] - state["energy"]
    return spent + estimate(state, mission, case)


def student_features(mission):
    """Your selected task description; initial version matches original."""
    return features(mission)


# STUDENT NOTE 8 (evaluation): verify() checks if a returned plan is valid by replaying the 
# actions and checking if the final state has both targets delivered. This is just a check to make sure that everything is working.
# if solve found an invalid path, it signals that there is a bug somewhere in the code.
def verify(mission, actions, rules):
    """Replay a returned plan with the movement model, without searching."""
    s = {"position": mission["start"], "energy": mission["energy"], "delivered": ()}
    for name in actions:
        action = next(a for a in ACTIONS if a[0] == name)
        s, reason = transition(s, action, mission, rules)
        if s is None:
            return False
    return len(s["delivered"]) == 2


# Below this point: supplied experiment/printing support. No edits required.
def show(label, mission, mode="breadth", rules=None, location_only=False, case=None, trace=False, candidate=False):
    rules = RULES if rules is None else rules
    result = solve(mission, mode, rules, location_only, case, trace, candidate)
    used = mission["energy"] - result["history"][-1]["energy"] if result["success"] else None
    print("\nRESULT", label, "success", result["success"], "expanded", result["expanded"],
          "moves", len(result["actions"]) if result["success"] else None, "energy_used", used,
          "verified", verify(mission, result["actions"], rules) if result["success"] else "N/A")
    print("PLAN", result["actions"])
    return result


def run_stage(stage):
    if stage == "inspect":
        print("BASELINE MAP")
        for row in MISSIONS["baseline"]["rows"]:
            print(row)
        show("baseline / complete key", MISSIONS["baseline"], trace=True)
    elif stage == "compare":
        # A diagnostic comparison on one fixed mission.
        show("baseline / location key", MISSIONS["baseline"], location_only=True, trace=True)
        show("baseline / complete key", MISSIONS["baseline"])
        # Retain one experience record and the same rules for both deployments.
        cases = build_experience()
        print("TRAINING RECORDS", cases)
        for key in ("new", "opened"):
            mission = MISSIONS[key]
            print("\nDEPLOYMENT", key, "energy", mission["energy"])
            for row in mission["rows"]:
                print(row)
            case = retrieve(mission, cases)
            print("FEATURES", features(mission), "RETRIEVED", case)
            show(key + " / breadth", mission)
            show(key + " / ordinary guidance", mission, "guided")
            show(key + " / experience guidance", mission, "guided", case=case)
    elif stage == "trial":
        original_cases = build_experience()
        # Keep the same solved training trajectories and their original labels.
        # A changed descriptor must encode training and evaluation consistently.
        candidate_cases = [dict(c, features=student_features(mission))
                           for c, mission in zip(original_cases, TRAINING)]
        impossible = make_mission("Low energy", MISSIONS["baseline"]["rows"], 3)
        for mission in [MISSIONS["new"], MISSIONS["opened"], impossible]:
            for candidate, cases in [(False, original_cases), (True, candidate_cases)]:
                case = retrieve(mission, cases, candidate)
                label = "candidate" if candidate else "original"
                print("RETRIEVED", label, mission["name"], case)
                show(label + " / " + mission["name"], mission, "guided",
                     case=case, candidate=candidate)
    else:
        raise ValueError("Choose inspect, compare, or trial")


if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) == 2 and sys.argv[1] in ("inspect", "compare", "trial") else "inspect"
    run_stage(stage)
