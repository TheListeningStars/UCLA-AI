# ============================================================
# MODULE 1 — EXPERIMENTAL SANDBOX 1
# A Rule Produces an Action
# ============================================================
#
# CENTRAL QUESTION:
# How can a system use information about its current
# situation to select an action?
#
# In this sandbox, you will:
# - predict system behavior
# - change the represented situation
# - compare outcomes
# - modify the decision mechanism
# - design your own test
#
# IMPORTANT:
# When you see PREDICT, make your prediction before
# running the program.
#
# The goal is explanation, not simply execution.
# ============================================================


# ------------------------------------------------------------
# THE SYSTEM
# ------------------------------------------------------------

# The system begins at a position and has a goal.
#
# Locations are represented as:
#
#     (row, column)

position = (0, 0)
goal = (0, 2)


# Separate each (row, column) tuple into two variables.
# This is called tuple unpacking.

row, col = position
goal_row, goal_col = goal


# ------------------------------------------------------------
# DECISION RULE
# ------------------------------------------------------------
#
# The system checks these conditions in order.

if col < goal_col:
    action = "move right"

elif row < goal_row:
    action = "move down"

else:
    action = "stop"


# ------------------------------------------------------------
# MAKE THE DECISION VISIBLE
# ------------------------------------------------------------

print("CURRENT SITUATION")
print("Position:", position)
print("Goal:", goal)

print()

print("DECISION")
print("Selected action:", action)


# ============================================================
# EXPERIMENT 1 — CHANGE THE SITUATION
# ============================================================
#
# Start by running the program exactly as written.
#
# BEFORE RUNNING:
#
# PREDICT:
# What action will the system select?
#
# After running:
#
# EXPLAIN:
# Which condition produced that action?
#
#
# ------------------------------------------------------------
# TEST 2
# ------------------------------------------------------------
#
# Change ONLY the goal:
#
#     position = (0, 0)
#     goal = (2, 0)
#
# PREDICT:
#
# What action will the system select now?
#
# Which condition do you expect to be True?
#
# Run the program.
#
#
# ------------------------------------------------------------
# TEST 3
# ------------------------------------------------------------
#
# Change the values to:
#
#     position = (0, 0)
#     goal = (0, 0)
#
# PREDICT:
#
# What action will the system select?
#
# Run the program.
#
#
# COMPARE THE THREE TESTS:
#
# The decision rule stayed exactly the same.
#
# What changed across the tests?
#
# Why did those changes produce different actions?
#
# What does this tell you about the relationship between
# represented information and behavior?


# ============================================================
# EXPERIMENT 2 — CONTROL THE BEHAVIOR
# ============================================================
#
# You now know something about how the system works.
#
# WITHOUT changing the decision rule, choose values for
# position and goal that make the program produce each
# of these actions:
#
#     "move right"
#
#     "move down"
#
#     "stop"
#
#
# For EACH case:
#
# 1. Choose your position and goal.
#
# 2. PREDICT the action before running the program.
#
# 3. Run the program.
#
# 4. Explain which condition produced the result.
#
#
# INVESTIGATE:
#
# Can you now intentionally control the system's behavior
# by changing only the represented situation?
#
# What does that suggest about the relationship between
# state and action?


# ============================================================
# EXPERIMENT 3 — CHANGE THE DECISION MECHANISM
# ============================================================
#
# So far, you have changed the situation while keeping
# the decision rule constant.
#
# Now we will do the opposite.
#
#
# STEP 1
#
# Set:
#
#     position = (0, 0)
#     goal = (2, 2)
#
#
# PREDICT:
#
# The goal is both to the RIGHT and BELOW the system.
#
# Which action will the program select?
#
# Run the program and observe the result.
#
#
# ------------------------------------------------------------
# STEP 2
# ------------------------------------------------------------
#
# Keep EXACTLY the same position and goal.
#
# Now change the order of the first two conditions.
#
# Replace:
#
#     if col < goal_col:
#         action = "move right"
#
#     elif row < goal_row:
#         action = "move down"
#
#
# with:
#
#     if row < goal_row:
#         action = "move down"
#
#     elif col < goal_col:
#         action = "move right"
#
#
# PREDICT:
#
# Will the selected action remain the same?
#
# Run the program.
#
#
# DIAGNOSE:
#
# The position did not change.
#
# The goal did not change.
#
# Yet the selected action changed.
#
# What changed inside the decision mechanism?
#
# Use the order in which the program evaluates
# conditions to explain the result.
#
#
# DEEPER QUESTION:
#
# In this situation, more than one action appears possible.
#
# How does THIS system resolve that situation?


# ============================================================
# EXPERIMENT 4 — DESIGN YOUR OWN TEST
# ============================================================
#
# Now design an experiment of your own.
#
# Your goal is to test something you think you understand
# about the decision mechanism.
#
#
# STEP 1 — QUESTION
#
# Write down a question you want to test.
#
# Examples:
#
# - Can I create another situation where changing rule
#   order changes the action?
#
# - Can I create a situation where rule order does NOT
#   matter?
#
# - Can I create two different states that produce the
#   same action?
#
#
# STEP 2 — PREDICTION
#
# Decide:
#
#     position = (?, ?)
#     goal = (?, ?)
#
# Predict:
#
# - which action will be selected
# - which condition will determine that action
#
#
# STEP 3 — RUN
#
# Run your experiment.
#
#
# STEP 4 — EVIDENCE
#
# Compare the observed result with your prediction.
#
#
# STEP 5 — EXPLANATION
#
# Explain WHY the program behaved as it did.
#
# Your explanation should refer to the actual conditions
# in the decision rule.


# ============================================================
# SYNTHESIS
# ============================================================
#
# Based on your experiments, explain:
#
# How does this system transform information about its
# current situation into an action?
#
# Your explanation should account for:
#
# - the represented state
# - the conditions
# - the order in which conditions are evaluated
# - the selected action
#
# Use evidence from at least TWO of your experiments.
#
#
# A useful structure to think about is:
#
#     STATE
#       ↓
#   CONDITIONS
#       ↓
#     ACTION
#
# But explain the mechanism in your own words.


# ============================================================
# WHAT CAN OUR SYSTEM DO NOW?
# ============================================================
#
# It can:
#
# - represent a current position
# - represent a goal
# - evaluate conditions
# - select an action
# - produce stable, predictable behavior
#
#
# ============================================================
# WHAT CAN IT STILL NOT DO?
# ============================================================
#
# This system makes only ONE decision.
#
# But suppose it actually performs the selected action.
#
# Its position would change.
#
# That new position would create a new situation.
#
# The system would then need to make ANOTHER decision.
#
#
# This creates our next question:
#
# How can a system repeatedly:
#
#     OBSERVE
#        ↓
#     DECIDE
#        ↓
#      ACT
#        ↓
#   OBSERVE AGAIN
#
# That is the problem we investigate in
# Experimental Sandbox 2.
# ============================================================