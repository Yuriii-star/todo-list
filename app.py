
import streamlit as st

# Page settings
st.set_page_config(
    page_title="My To-Do List",
    page_icon="📝",
    layout="centered"
)

# Initialize tasks
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Title
st.title("📝 My To-Do List")
st.write("Organize your day, one task at a time!")

st.divider()

# Add task section
st.subheader("➕ Add a New Task")

new_task = st.text_input(
    "Enter your task:",
    placeholder="What do you need to do?"
)

if st.button("Add Task"):
    if new_task.strip():
        st.session_state.tasks.append({
            "name": new_task.strip(),
            "completed": False
        })
        st.success("Task added successfully!")
        st.rerun()
    else:
        st.warning("Please enter a task.")

st.divider()

# Display tasks
st.subheader("📋 Your Tasks")

if len(st.session_state.tasks) == 0:
    st.info("You don't have any tasks yet!")

else:
    for i, task in enumerate(st.session_state.tasks):

        col1, col2 = st.columns([4, 1])

        with col1:
            completed = st.checkbox(
                task["name"],
                value=task["completed"],
                key=f"task_{i}"
            )

            st.session_state.tasks[i]["completed"] = completed

        with col2:
            if st.button("🗑️", key=f"delete_{i}"):
                st.session_state.tasks.pop(i)
                st.rerun()

# Progress
total = len(st.session_state.tasks)
completed = sum(
    task["completed"] for task in st.session_state.tasks
)

st.divider()

st.subheader("📊 Progress")

if total > 0:
    st.progress(completed / total)
    st.write(f"Completed: {completed}/{total} tasks")
else:
    st.write("No tasks to track yet!")

# Footer
st.caption("Made with Python and Streamlit ❤️")
