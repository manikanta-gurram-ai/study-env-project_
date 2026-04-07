from study_env import StudyEnv

def run():
    # create environment
    env = StudyEnv()

    # choose difficulty: easy / medium / hard
    state = env.reset(level="medium")

    total_reward = 0

    print("🚀 Starting Study Simulation...\n")

    # run steps
    for i in range(10):
        action = i % len(env.current_tasks)

        state, reward, done = env.step(action)
        total_reward += reward

        print(f"Time left: {state}, Reward: {reward}")

        if done:
            print("\n✅ Finished studying!")
            break

    # final results
    print("\n📊 Final Results:")
    print("Total Reward:", total_reward)
    print("Final Score:", env.grader())


# run file
if __name__ == "__main__":
    run()