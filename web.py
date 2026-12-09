import streamlit as st

import todo_operations


def add_todo():
    todo = st.session_state["new_todo"].strip()
    if todo:
        todo_operations.add_todo(todo)
        st.session_state["new_todo"] = " "


todos = todo_operations.read_todos()

st.title("Web TODOAPP")

st.subheader("Esta es mi version de una aplicacion de tareas pendientes.")
st.write("Web TodoApp fue creada para apoyarte en la productividad.")

for index, todo in enumerate(todos):
    key = f"{index}.{todo}"
    checkbox = st.checkbox(todo, key=key)
    if checkbox:
        todos.pop(index)
        todo_operations.save_todos(todos)
        st.session_state.pop(key, None)
        st.rerun()


st.text_input(
    label="",
    placeholder="Ingresa una tarea pendiente: ",
    on_change=add_todo,
    key="new_todo",
)
