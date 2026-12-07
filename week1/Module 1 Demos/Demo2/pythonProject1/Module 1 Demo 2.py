# ============================================================
# MODULE 1 — EXPERIMENTAL SANDBOX 2
# From One Decision to Ongoing Behavior
# ============================================================
#
# CENTRAL QUESTION:
# How can one decision become a sequence of behavior?
#
# In Experimental Sandbox 1, the system made one decision.
#
# In this sandbox, the same basic decision rule will be
# repeated as the system's state changes.
#
# You will investigate how individual decisions become
# behavior over time.
#
# IMPORTANT:
# When you see PREDICT, make your prediction before
# running the program.
#
# The goal is explanation, not simply execution.
# ============================================================


# ------------------------------------------------------------
# DEFINE THE STARTING SITUATION
# ------------------------------------------------------------

# Locations are represented as:
#
#     (row, column)

position = (0, 0)
goal = (2, 2)


# Store the positions the system visits.
path = [position]


# Maximum number of decisions the system may make.
max_steps = 6


# ------------------------------------------------------------
# REPEAT THE DECISION PROCESS
# ------------------------------------------------------------

for step in range(max_steps):

    # Read the CURRENT state.
    row, col = position
    goal_row, goal_col = goal


    # --------------------------------------------------------
    # DECIDE
    # --------------------------------------------------------
    #
    # This is the same basic decision rule used
    # in Experimental Sandbox 1.

    if col < goal_col:

        action = "move right"

        # Moving right increases the column by 1.
        next_position = (row, col + 1)


    elif row < goal_row:

        action = "move down"

        # Moving down increases the row by 1.
        next_position = (row + 1, col)


    else:

        action = "stop"
        next_position = position


    # --------------------------------------------------------
    # MAKE THE DECISION VISIBLE
    # --------------------------------------------------------

    print("STEP", step + 1)
    print("  Current position:", position)
    print("  Selected action: ", action)
    print("  Next position:   ", next_position)


    # --------------------------------------------------------
    # UPDATE THE STATE
    # --------------------------------------------------------
    #
    # The selected action has produced a new position.
    #
    # That new position now becomes the CURRENT position.
    #
    # On the next trip through the loop, the system will
    # make its next decision from this updated state.

    position = next_position


    # Add the new position to the path.
    path.append(position)

    print()


    # --------------------------------------------------------
    # CHECK FOR SUCCESS
    # --------------------------------------------------------

    if position == goal:

        print("GOAL REACHED")

        # Stop repeating once the goal has been reached.
        break


# ------------------------------------------------------------
# SHOW THE COMPLETE BEHAVIOR
# ------------------------------------------------------------

print()
print("-" * 40)
print("COMPLETE PATH")
print(path)


# ============================================================
# EXPERIMENT 1 — PREDICT THE TRAJECTORY
# ============================================================
#
# Begin with:
#
#     position = (0, 0)
#     goal = (2, 2)
#
#
# PREDICT:
#
# Before running the program, predict the COMPLETE path.
#
# Write down each position you expect the system
# to visit.
#
# For example:
#
#     Start:  (0, 0)
#     Step 1: (?, ?)
#     Step 2: (?, ?)
#     Step 3: (?, ?)
#     ...
#
#
# RUN:
#
# Run the program.
#
#
# OBSERVE:
#
# Compare your prediction with the printed:
#
#     COMPLETE PATH
#
#
# EXPLAIN:
#
# Why does the system make a different decision
# after its position changes?
#
# What information from one step becomes important
# during the next step?


# ============================================================
# EXPERIMENT 2 — CHANGE THE GOAL
# ============================================================
#
# Now change ONLY the goal:
#
#     position = (0, 0)
#     goal = (3, 1)
#
#
# Keep the decision rule unchanged.
#
#
# PREDICT:
#
# Before running:
#
# 1. What will the first action be?
#
# 2. What complete path do you expect?
#
# 3. How many decisions will the system make
#    before reaching the goal?
#
#
# RUN:
#
# Run the program.
#
#
# COMPARE:
#
# Compare this trajectory with Experiment 1.
#
#
# EXPLAIN:
#
# The decision rule stayed the same.
#
# Why did changing the goal change the complete
# sequence of behavior?
#
# At what point did the action change from
# "move right" to "move down"?


# ============================================================
# EXPERIMENT 3 — BREAK THE STATE TRANSITION
# ============================================================
#
# Now investigate what makes repeated decision-making
# produce an actual trajectory.
#
#
# Restore:
#
#     position = (0, 0)
#     goal = (2, 2)
#
#
# Find this line inside the loop:
#
#     position = next_position
#
#
# Temporarily turn it into a comment:
#
#     # position = next_position
#
#
# Python will still CALCULATE next_position.
#
# But the current position will no longer be updated.
#
#
# PREDICT:
#
# Before running:
#
# 1. What position do you expect the system to observe
#    on Step 1?
#
# 2. What position do you expect it to observe
#    on Step 2?
#
# 3. Will the selected action change over time?
#
# 4. Will the system reach the goal?
#
#
# RUN:
#
# Run the program.
#
#
# OBSERVE:
#
# Pay particular attention to:
#
#     Current position
#
# and:
#
#     Selected action
#
# across the repeated steps.
#
#
# DIAGNOSE:
#
# The program can still calculate a next position.
#
# Why does the overall behavior fail to progress?
#
# What role does:
#
#     position = next_position
#
# play in producing the sequence of behavior?
#
#
# After finishing this experiment, restore:
#
#     position = next_position


# ============================================================
# EXPERIMENT 4 — DESIGN A TRAJECTORY
# ============================================================
#
# Now create an experiment of your own.
#
# Choose a starting position and goal that require
# the system to make at least THREE decisions.
#
#
# STEP 1 — DESIGN
#
# Choose:
#
#     position = (?, ?)
#     goal = (?, ?)
#
#
# STEP 2 — PREDICT
#
# Before running, write down:
#
# - the first action
# - the complete predicted path
# - the number of decisions you expect
#
#
# STEP 3 — RUN
#
# Run the program.
#
#
# STEP 4 — COMPARE
#
# Compare the observed path with your prediction.
#
#
# STEP 5 — EXPLAIN
#
# Explain why each action followed from the state
# created by the previous action.
#
# Your explanation should describe the mechanism,
# rather than simply listing the path.


# ============================================================
# SYNTHESIS
# ============================================================
#
# Based on your experiments, explain:
#
# How does a sequence of individual decisions become
# ongoing behavior?
#
#
# Your explanation should account for:
#
# - the current state
# - the decision rule
# - the selected action
# - the resulting new state
# - why the new state affects the next decision
#
#
# Use evidence from at least TWO experiments.
#
#
# After investigating the system, we can summarize
# the structure as:
#
#     OBSERVE
#        ↓
#     DECIDE
#        ↓
#      ACT
#        ↓
#   NEW STATE
#        ↓
#     REPEAT
#
# Explain this process in your own words.


# ============================================================
# WHAT CAN OUR SYSTEM DO NOW?
# ============================================================
#
# It can:
#
# - represent its current position
# - represent a goal
# - select an action
# - update its state
# - make another decision from the new state
# - produce a trajectory over time
#
#
# ============================================================
# WHAT CAN IT STILL NOT DO?
# ============================================================
#
# The system currently represents only:
#
#     position
#     goal
#
#
# Suppose something now blocks the path.
#
# The obstacle may exist in the environment,
# but our current decision process has no information
# about it.
#
#
# This creates the next question:
#
# What happens when important information exists
# in the environment but is absent from the
# system's representation?
#
#
# That is the problem we investigate in
# Experimental Sandbox 3.
# ============================================================