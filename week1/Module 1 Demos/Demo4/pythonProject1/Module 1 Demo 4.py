# ============================================================
# MODULE 1 — EXPERIMENTAL SANDBOX 4
# Choosing Among Alternatives
# ============================================================
#
# CENTRAL QUESTION:
# How can a system choose when several actions are possible?
#
#
# In Experimental Sandbox 3, the system learned to use
# obstacle information to reject a blocked move.
#
# But rejecting one action created a new problem:
#
#     What should the system do instead?
#
#
# In this sandbox, the system will begin considering
# several possible actions before committing to one.
#
# IMPORTANT:
# When you see PREDICT, make your prediction before
# running the program.
#
# The goal is to discover what becomes possible when
# a system compares alternatives—and what problem
# still remains.
# ============================================================


# ------------------------------------------------------------
# DEFINE THE CURRENT SITUATION
# ------------------------------------------------------------

position = (1, 1)
goal = (0, 3)

# Locations the system cannot enter.
obstacles = {(1, 2)}

# The actions the system can consider.
actions = ["up", "down", "left", "right"]


# ------------------------------------------------------------
# FUNCTION: APPLY AN ACTION
# ------------------------------------------------------------
#
# This function answers:
#
#     "If I perform this action from this position,
#      where will I end up?"
#
# A function allows us to reuse the same instructions
# for several possible actions.

def apply_action(position, action):

    row, col = position

    if action == "up":
        return (row - 1, col)

    elif action == "down":
        return (row + 1, col)

    elif action == "left":
        return (row, col - 1)

    elif action == "right":
        return (row, col + 1)


# ------------------------------------------------------------
# FUNCTION: ESTIMATE DISTANCE TO THE GOAL
# ------------------------------------------------------------
#
# To compare alternatives, the system needs some way
# to evaluate them.
#
# We will use a simple estimate:
#
#     horizontal distance
#            +
#     vertical distance
#
# Smaller values mean the resulting position appears
# closer to the goal.
#
# This measure is often called Manhattan distance.

def distance_to_goal(position):

    row, col = position
    goal_row, goal_col = goal

    row_distance = abs(row - goal_row)
    col_distance = abs(col - goal_col)

    return row_distance + col_distance


# ============================================================
# EXPERIMENT 1 — GENERATE AND COMPARE ALTERNATIVES
# ============================================================
#
# Earlier systems usually committed to one action
# as soon as a condition matched.
#
# This system will do something different:
#
# it will keep several possibilities available
# long enough to compare them.
#
#
# BEFORE RUNNING:
#
# Complete these predictions:
#
# ACTION      NEXT POSITION      BLOCKED?      DISTANCE
#
# up          __________         ________      ________
# down        __________         ________      ________
# left        __________         ________      ________
# right       __________         ________      ________
#
#
# Predicted selected action: ______________________
#
#
# RUN THE PROGRAM.
# ============================================================


# Store the alternatives that remain possible.
#
# Each item we save will contain:
#
#     action
#     resulting position
#     distance to goal

possibilities = []


print("CURRENT SITUATION")
print("Position:", position)
print("Goal:", goal)
print("Obstacles:", obstacles)

print()
print("EVALUATING ALTERNATIVES")
print("-" * 45)


# Examine each possible action.

for action in actions:

    # Predict where the action would lead.
    next_position = apply_action(position, action)

    # Check whether that position is blocked.
    blocked = next_position in obstacles

    print("Action:", action)
    print("  Resulting position:", next_position)
    print("  Blocked:", blocked)


    # Only unblocked alternatives remain available
    # for comparison.

    if not blocked:

        # Evaluate the resulting position.
        distance = distance_to_goal(next_position)

        print("  Distance to goal:", distance)


        # Save the alternative for later comparison.
        possibilities.append(
            (action, next_position, distance)
        )

    print()


# ------------------------------------------------------------
# COMPARE THE SURVIVING ALTERNATIVES
# ------------------------------------------------------------
#
# We now have several possibilities stored at once.
#
# The system will examine them one at a time while
# remembering the best alternative found so far.

best_action = None
best_position = None
best_distance = None


for action, next_position, distance in possibilities:

    # The first alternative becomes the temporary best.

    if best_distance is None:

        best_action = action
        best_position = next_position
        best_distance = distance


    # Replace the current best only if another option
    # has a smaller distance.

    elif distance < best_distance:

        best_action = action
        best_position = next_position
        best_distance = distance


print("-" * 45)
print("SELECTED ACTION")
print("Action:", best_action)
print("Resulting position:", best_position)
print("Distance to goal:", best_distance)


# ------------------------------------------------------------
# AFTER RUNNING
# ------------------------------------------------------------
#
# Compare the output with your predictions.
#
# EXPLAIN:
#
# 1. Why was "right" rejected?
#
# 2. Why were other actions still available?
#
# 3. What information allowed the system to compare
#    the remaining alternatives?
#
# 4. How is this different from Sandbox 3, where the
#    system could reject a blocked action but could not
#    choose among the alternatives that remained?
#
#
# DISCOVERY:
#
# What new computational work is the system performing
# before it commits to an action?


# ============================================================
# EXPERIMENT 2 — CHANGE THE GOAL
# ============================================================
#
# Keep:
#
#     position = (1, 1)
#     obstacles = {(1, 2)}
#
#
# Change:
#
#     goal = (0, 3)
#
# to:
#
#     goal = (3, 1)
#
#
# PREDICT:
#
# 1. Which actions will still be possible?
#
# 2. Will the resulting positions change?
#
# 3. Will their distance values change?
#
# 4. Which action will now be selected?
#
#
# RUN THE PROGRAM.
#
#
# COMPARE:
#
# Did changing the goal change what actions were
# POSSIBLE?
#
# Or did it change how the same alternatives
# were EVALUATED?
#
#
# EXPLAIN:
#
# What role does the goal play in determining
# which alternative appears better?


# ============================================================
# EXPERIMENT 3 — WHEN THE EVALUATION CANNOT DECIDE
# ============================================================
#
# In Sandbox 1, you discovered that execution order can
# matter when more than one condition is applicable.
#
# Does ordering disappear once a system explicitly
# compares alternatives?
#
#
# Set:
#
#     position = (1, 1)
#     goal = (0, 2)
#     obstacles = set()
#
#
# "set()" creates an empty set, so there are no obstacles.
#
#
# BEFORE RUNNING:
#
# Calculate the resulting positions for:
#
#     up
#     right
#
#
# Then calculate their distances to the goal.
#
#
# PREDICT:
#
# Which action will the program select?
#
#
# RUN THE PROGRAM.
#
#
# ------------------------------------------------------------
# NOW CHANGE ONLY THE ACTION ORDER
# ------------------------------------------------------------
#
# Change:
#
#     actions = ["up", "down", "left", "right"]
#
# to:
#
#     actions = ["right", "down", "left", "up"]
#
#
# Keep position, goal, and obstacles exactly the same.
#
#
# PREDICT:
#
# Will the selected action change?
#
#
# RUN THE PROGRAM.
#
#
# DIAGNOSE:
#
# Why can action order still matter when two alternatives
# receive exactly the same evaluation?
#
#
# What does this tell you about the limits of the
# evaluation measure?
#
#
# DEEPER QUESTION:
#
# If two moves look equally good after ONE step,
# how could the system determine which one leads
# to the better outcome later?


# ============================================================
# EXPERIMENT 4 — WHEN THE BEST IMMEDIATE MOVE FAILS
# ============================================================
#
# So far, the system evaluates only the position that
# results from ONE action.
#
# We will now test whether the action that looks best
# immediately must also lead to the best future outcome.
#
#
# Replace the current situation with:
#
#     position = (2, 1)
#     goal = (0, 4)
#
#     obstacles = {
#         (1, 2),
#         (1, 3),
#         (1, 4),
#         (2, 3)
#     }
#
#
# Restore:
#
#     actions = ["up", "down", "left", "right"]
#
#
# BEFORE RUNNING:
#
# PREDICT:
#
# 1. Which immediate actions are blocked?
#
# 2. Which unblocked action has the smallest distance
#    to the goal?
#
# 3. Which action will the system select?
#
#
# RUN THE PROGRAM.
#
#
# ------------------------------------------------------------
# NOW TEST WHAT HAPPENS AFTER THAT DECISION
# ------------------------------------------------------------
#
# The program selected the action that looked best
# after ONE step.
#
# Now change:
#
#     position = best_position
#
# near the top of the file by manually replacing
# the starting position with the selected position.
#
# Run the program again.
#
#
# Continue this process for several decisions:
#
# 1. Run the program.
# 2. Record the selected action and resulting position.
# 3. Replace "position" with that resulting position.
# 4. Run again.
#
#
# OBSERVE:
#
# Does repeatedly choosing the best immediate move
# lead smoothly to the goal?
#
#
# DIAGNOSE:
#
# If the system gets trapped or repeatedly makes
# locally attractive choices, explain WHY.
#
#
# Consider:
#
# - What information does distance_to_goal use?
#
# - What future information does it ignore?
#
# - Can an action move temporarily farther from the goal
#   while still being necessary for a successful path?
#
#
# MECHANISM QUESTION:
#
# Why is evaluating only the NEXT state insufficient
# when the quality of an action depends on what happens
# several decisions later?


# ============================================================
# SYNTHESIS
# ============================================================
#
# Based on your experiments, explain:
#
# How is the decision process in this sandbox different
# from the rule-based systems earlier in Module 1?
#
#
# Your explanation should account for:
#
# - generating possible actions
# - predicting resulting states
# - rejecting blocked alternatives
# - evaluating remaining alternatives
# - comparing alternatives
# - selecting one action
#
#
# Then explain the limitation you discovered in
# Experiment 4.
#
#
# Why can a system compare immediate alternatives
# correctly and still make a poor longer-term decision?
#
#
# Use evidence from at least TWO experiments.


# ============================================================
# MODULE 1 — WHAT HAVE WE BUILT?
# ============================================================
#
# Across the four Module 1 sandboxes, the system
# progressively gained new capabilities.
#
#
# SANDBOX 1
#
# REPRESENTED STATE
#       ↓
# CONDITIONS
#       ↓
# ACTION
#
# The system could use information about its current
# situation to select one action.
#
#
# SANDBOX 2
#
# OBSERVE
#    ↓
# DECIDE
#    ↓
# ACT
#    ↓
# NEW STATE
#    ↓
# REPEAT
#
# The system could make repeated decisions and produce
# a trajectory over time.
#
#
# SANDBOX 3
#
# REPRESENTED INFORMATION
#          ↓
# DECISION PROCESS
#          ↓
# ACTION
#
# Additional information became useful only when the
# decision process actually used it.
#
#
# SANDBOX 4
#
# CURRENT STATE
#       ↓
# POSSIBLE ACTIONS
#       ↓
# POSSIBLE NEXT STATES
#       ↓
# EVALUATION
#       ↓
# COMPARISON
#       ↓
# SELECTION
#
# The system can now hold several alternatives open
# long enough to compare them before acting.


# ============================================================
# WHAT CAN OUR SYSTEM DO NOW?
# ============================================================
#
# It can:
#
# - represent a situation
# - repeatedly update its state
# - represent environmental constraints
# - reject blocked actions
# - generate several alternatives
# - predict immediate consequences
# - evaluate alternatives
# - compare them
# - select among them
#
#
# ============================================================
# WHAT CAN IT STILL NOT DO?
# ============================================================
#
# Experiment 4 exposed the remaining problem.
#
# The system evaluates only:
#
#     CURRENT STATE
#          ↓
#      ONE ACTION
#          ↓
#     NEXT STATE
#
#
# But a useful decision may depend on:
#
#     CURRENT STATE
#          ↓
#      ACTION
#          ↓
#     FUTURE STATE
#          ↓
#      ACTION
#          ↓
#     FUTURE STATE
#          ↓
#         ...
#
#
# An action that looks best immediately may lead
# somewhere poor later.
#
# An action that looks worse immediately may create
# better possibilities later.
#
#
# The system therefore needs a way to examine
# MULTIPLE POSSIBLE FUTURES before committing.
#
#
# This creates a new computational problem:
#
# How can a system systematically explore a space
# of possible states and actions?
#
#
# The mechanism used to solve that problem is:
#
#                         SEARCH
#
#
# Module 1 ends here.
#
# The next stage of the course begins by investigating
# how search makes systematic exploration possible.
# ============================================================