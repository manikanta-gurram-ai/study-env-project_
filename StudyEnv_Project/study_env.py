import random

class StudyEnv:
    def __init__(self):
        self.all_subjects = ["Math", "Physics", "Chemistry", "Biology"]
        self.history = []

    def reset(self, level="easy"):
        if level == "easy":
            self.time_left = 3
            self.energy = 10
            self.reward_bonus = 2
        elif level == "medium":
            self.time_left = 5
            self.energy = 8
            self.reward_bonus = 1
        else:  # hard
            self.time_left = 7
            self.energy = 6
            self.reward_bonus = 0

        # shuffle subjects for randomness
        self.current_tasks = random.sample(self.all_subjects, 3)
        self.history = []

        return self.time_left

    def step(self, action):
        subject = self.current_tasks[action]

        # reward logic (smart)
        if subject in self.history:
            reward = -2   # penalty for repetition
        else:
            reward = 5 + self.reward_bonus

        # energy logic
        energy_cost = random.randint(1, 3)
        self.energy -= energy_cost

        if self.energy <= 0:
            reward -= 5  # tired penalty

        # update state
        self.history.append(subject)
        self.time_left -= 1

        done = self.time_left == 0

        print(f"Studied: {subject}")
        print(f"Energy left: {self.energy}")
        print(f"Reward: {reward}")

        return self.time_left, reward, done

    def grader(self):
        unique = len(set(self.history))
        total = len(self.current_tasks)

        diversity_score = unique / total if total > 0 else 0
        energy_score = max(self.energy, 0) / 10

        final_score = (0.6 * diversity_score) + (0.4 * energy_score)

        return round(final_score, 2)