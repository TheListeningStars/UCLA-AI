# ============================================================
# MODULE 1 — EXPERIMENTAL SANDBOX 3
# When Does Represented Information Change Behavior?
# ============================================================
#
# CENTRAL QUESTION:
# When does information represented by a system actually
# influence what the system does?
#
#
# In Experimental Sandbox 2, the system could:
#
# - represent its current position
# - represent a goal
# - select an action
# - update its state
# - produce a trajectory over time
#
#
# In this sandbox, we add one new piece of information:
#
#     an obstacle
#
#
# You will investigate whether simply representing
# that information is enough to change behavior.
#
#
# IMPORTANT:
# When you see PREDICT, make your prediction before
# running the program.
#
# The goal is to explain WHY the system behaves
# as it does.
# ============================================================


# ------------------------------------------------------------
# DEFINE THE SITUATION
# ------------------------------------------------------------

position = (0, 0)
goal = (2, 2)

# Store blocked locations in a Python set.
#
# The obstacle is located at row 1, column 2.
obstacles = {(1, 2)}

# Store the positions visited by the system.
path = [position]

# Maximum number of decisions the system may make.
max_steps = 6


# ------------------------------------------------------------
# REPEAT THE DECISION PROCESS
# ------------------------------------------------------------

for step in range(max_steps):

    # Read the current position and goal.
    row, col = position
    goal_row, goal_col = goal


    # --------------------------------------------------------
    # DECIDE
    # --------------------------------------------------------
    #
    # This is the same basic decision rule used
    # in Experimental Sandbox 2.

    if col < goal_col:

        action = "move right"
        next_position = (row, col + 1)


    elif row < goal_row:

        action = "move down"
        next_position = (row + 1, col)


    else:

        action = "stop"
        next_position = position


    # --------------------------------------------------------
    # CHECK THE PROPOSED POSITION
    # --------------------------------------------------------
    #
    # "in" checks whether next_position appears in
    # the obstacle set.
    #
    # The result is either True or False.

    blocked = next_position in obstacles


    # --------------------------------------------------------
    # MAKE THE INTERNAL PROCESS VISIBLE
    # --------------------------------------------------------

    print("STEP", step + 1)

    print("  Current position: ", position)
    print("  Selected action:  ", action)
    print("  Proposed position:", next_position)
    print("  Obstacle detected:", blocked)


    # --------------------------------------------------------
    # UPDATE THE STATE
    # --------------------------------------------------------

    position = next_position

    path.append(position)

    print()


    # Stop once the goal is reached.

    if position == goal:

        print("GOAL REACHED")
        break


# ------------------------------------------------------------
# SHOW THE COMPLETE TRAJECTORY
# ------------------------------------------------------------

print()
print("-" * 40)
print("COMPLETE PATH")
print(path)


# ============================================================
# EXPERIMENT 1 — THE SURPRISING COLLISION
# ============================================================
#
# Begin with:
#
#     position = (0, 0)
#     goal = (2, 2)
#     obstacles = {(1, 2)}
#
#
# PREDICT:
#
# Before running the program:
#
# 1. What complete path do you expect?
#
# 2. At which step do you expect the obstacle
#    to be detected?
#
# 3. What do you predict will happen when the
#    obstacle is detected?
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
#     Obstacle detected:
#
# and:
#
#     Proposed position:
#
#
# EXPLAIN:
#
# The system can report:
#
#     Obstacle detected: True
#
# Yet what happens next?
#
# How can the program detect the obstacle and still
# move into that location?
#
# Use the actual code to support your explanation.


# ============================================================
# EXPERIMENT 2 — MOVE THE OBSTACLE
# ============================================================
#
# Now change ONLY the obstacle:
#
#     obstacles = {(0, 1)}
#
#
# Keep:
#
#     position = (0, 0)
#     goal = (2, 2)
#
#
# PREDICT:
#
# 1. When will the obstacle be detected now?
#
# 2. Will the system respond differently because the
#    obstacle appears earlier in the trajectory?
#
# 3. Will the complete path change?
#
#
# RUN:
#
# Run the program.
#
#
# COMPARE:
#
# Compare Experiment 1 and Experiment 2.
#
# The obstacle changed location.
#
# What changed in the program's output?
#
# What stayed the same about the selected behavior?
#
#
# DIAGNOSE:
#
# Find the line:
#
#     blocked = next_position in obstacles
#
#
# Then find the lines that actually determine:
#
#     action
#
# and:
#
#     next_position
#
#
# Does the value of "blocked" currently participate
# in changing either of them?
#
#
# Based on the evidence, explain why obstacle detection
# alone does not change the trajectory.


# ============================================================
# EXPERIMENT 3 — MAKE THE INFORMATION CONSEQUENTIAL
# ============================================================
#
# So far, the program represents and detects the obstacle,
# but that information does not alter the selected move.
#
# Now change the mechanism.
#
#
# Restore:
#
#     obstacles = {(1, 2)}
#
#
# Find:
#
#     blocked = next_position in obstacles
#
#
# Immediately AFTER it, add:
#
#     if blocked:
#         next_position = position
#         action = "stay"
#
#
# The section should now look like:
#
#     blocked = next_position in obstacles
#
#     if blocked:
#         next_position = position
#         action = "stay"
#
#
# PREDICT:
#
# Before running:
#
# 1. Will the system still enter the obstacle?
#
# 2. What will happen when "blocked" becomes True?
#
# 3. Will the system reach the goal?
#
# 4. What do you expect to happen on the NEXT step
#    after the system stays in place?
#
#
# RUN:
#
# Run the program.
#
#
# OBSERVE:
#
# Compare this trajectory with Experiment 1.
#
# Look closely at the repeated steps after the obstacle
# is detected.
#
#
# EXPLAIN:
#
# What changed in the relationship between:
#
#     blocked
#
# and:
#
#     action / next_position
#
#
# Why does obstacle information now influence behavior?
#
#
# MECHANISM QUESTION:
#
# What had to change in the program before represented
# obstacle information became behaviorally consequential?


# ============================================================
# EXPERIMENT 4 — DIAGNOSE THE NEW FAILURE
# ============================================================
#
# The modification in Experiment 3 solved one problem:
#
# the system no longer moves into the obstacle.
#
#
# But observe what happens next.
#
#
# PREDICT:
#
# If the system remains in the same position after
# detecting the obstacle, what do you expect it to
# observe on the next step?
#
# What decision do you expect it to make again?
#
#
# RUN:
#
# Run the modified program again if necessary and examine
# the repeated steps after the obstacle is encountered.
#
#
# DIAGNOSE:
#
# Why does the system become stuck?
#
#
# It can now determine:
#
#     "This move is blocked."
#
#
# But what information or capability is still missing
# if the system is going to continue toward the goal?
#
#
# Consider:
#
# - What other actions might be possible?
#
# - How could the system represent those alternatives?
#
# - If several actions are possible, how could it decide
#   which one to choose?
#
#
# You do not need to code the solution yet.
#
# Your task is to identify the NEW computational problem
# created by the repair.


# ============================================================
# SYNTHESIS
# ============================================================
#
# Based on your experiments, answer:
#
# Why can a system contain information that still fails
# to influence its behavior?
#
#
# Your explanation should refer specifically to:
#
#     obstacles
#
#     blocked
#
#     action
#
#     next_position
#
#
# Compare the original program with the modified program
# from Experiment 3.
#
#
# Use evidence from at least TWO experiments.
#
#
# A useful distinction is:
#
#     REPRESENTED INFORMATION
#
#             versus
#
#     DECISION-RELEVANT INFORMATION
#
#
# Explain the difference in your own words.


# ============================================================
# WHAT CAN OUR SYSTEM DO NOW?
# ============================================================
#
# It can:
#
# - represent its current position
# - represent a goal
# - represent an obstacle
# - detect whether a proposed move is blocked
# - use obstacle information to reject a blocked move
# - update its state over time
#
#
# ============================================================
# WHAT CAN IT STILL NOT DO?
# ============================================================
#
# The system can now reject one bad action.
#
# But rejecting an action does not tell the system
# which alternative action it should choose.
#
#
# Several other actions might be possible:
#
#     move up
#     move down
#     move left
#     move right
#
#
# The next problem is therefore different:
#
# How can a system generate several possible actions,
# evaluate them, and choose among them before acting?
#
#
# That is the problem we investigate in
# Experimental Sandbox 4.
# ============================================================