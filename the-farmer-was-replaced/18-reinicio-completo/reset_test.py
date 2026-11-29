# Tests the full reset in a simulation: your real farm stays as it was.
seconds = simulate("reset", {}, {}, {}, 1, 10000)
quick_print("seconds", seconds)
