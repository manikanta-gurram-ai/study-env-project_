import streamlit as st
import matplotlib.pyplot as plt
from study_env import StudyEnv

st.set_page_config(page_title="Smart Study Planner", page_icon="📚")

st.title("📚 Smart Study Planner RL Environment")

# Select difficulty
level = st.selectbox("Choose Level", ["easy", "medium", "hard"])

# Initialize session
if "env" not in st.session_state:
    st.session_state.env = StudyEnv()
    st.session_state.started = False
    st.session_state.total_reward = 0
    st.session_state.rewards = []

# Start button
if st.button("Start Study"):
    st.session_state.env.reset(level=level)
    st.session_state.started = True
    st.session_state.total_reward = 0
    st.session_state.rewards = []
    st.success("Study Session Started 🚀")

# Run simulation
if st.session_state.started:
    env = st.session_state.env

    st.subheader("📊 Study Progress")

    for i in range(len(env.current_tasks)):
        action = i % len(env.current_tasks)

        state, reward, done = env.step(action)
        st.session_state.total_reward += reward
        st.session_state.rewards.append(reward)

        st.write(f"📖 Studied: {env.current_tasks[action]}")
        st.write(f"⏳ Time left: {state}")
        st.write(f"⚡ Energy: {env.energy}")
        st.write(f"🏆 Reward: {reward}")
        st.write("---")

        if done:
            st.success("🎉 Finished studying!")
            break

    # Final results
    st.subheader("📈 Final Results")
    st.write("Total Reward:", st.session_state.total_reward)
    st.write("Final Score:", env.grader())

    # 📊 GRAPH
    st.subheader("📊 Study Performance Graph")

    subjects = env.history
    rewards = st.session_state.rewards

    # colors based on reward
    colors = []
    for r in rewards:
        if r > 4:
            colors.append("green")
        elif r > 0:
            colors.append("orange")
        else:
            colors.append("red")

    plt.figure()
    plt.bar(subjects, rewards, color=colors)
    plt.xlabel("Subjects")
    plt.ylabel("Rewards")
    plt.title("Study Performance")
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    st.pyplot(plt)