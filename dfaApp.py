import streamlit as st
from graphviz import Digraph

class DFA:
    def __init__(self, states, alphabet, transitions, start_state, accept_states):
        self.states = states
        self.alphabet = alphabet
        self.transitions = transitions
        self.start_state = start_state
        self.accept_states = accept_states
        self.current_state = start_state

    def reset(self):
        self.current_state = self.start_state

    def run(self, input_str):
        self.reset()
        for symbol in input_str:
            key = (self.current_state, symbol)
            if key not in self.transitions:
                return False
            self.current_state = self.transitions[key]
        return self.current_state in self.accept_states

def visualize_dfa(states, alphabet, transitions, start_state, accept_states):
    dot = Digraph()
    dot.attr(rankdir='LR', bgcolor='honeydew')  # horizontal layout, soft background
    for state in states:
        fillcolor = 'lightcoral' if state == start_state else ('mediumseagreen' if state in accept_states else 'lightyellow')
        dot.node(state, state, shape='circle', style='filled', fillcolor=fillcolor, fontcolor='black', penwidth='2')
    dot.node('', shape='none', height='0', width='0')
    dot.edge('', start_state, color='gold', penwidth='3')
    for (src, sym), dst in transitions.items():
        dot.edge(src, dst, label=sym, color='slateblue', fontcolor='slateblue', penwidth='2')
    st.graphviz_chart(dot)

# Stylish CSS for a modern vibrant UI
st.markdown("""
<style>
body {
    background: linear-gradient(120deg, #89f7fe 0%, #66a6ff 100%);
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    color: #212121;
}
h1 {
    color: #004d40;
    text-align: center;
    font-weight: 700;
    text-shadow: 1px 1px 2px #81c784;
}
.stTextInput>div>input, .stTextArea>div>textarea {
    border: 2px solid #004d40 !important;
    border-radius: 10px !important;
    padding: 10px !important;
    font-size: 18px !important;
    background: #e0f2f1 !important;
    color: #004d40 !important;
}
.stButton>button {
    background: linear-gradient(90deg, #ff8a65 0%, #ff7043 100%) !important;
    color: white !important;
    border-radius: 12px !important;
    height: 48px !important;
    font-size: 20px !important;
    font-weight: bold !important;
    box-shadow: 2px 2px 6px #d84315;
    transition: background 0.3s ease;
}
.stButton>button:hover {
    background: linear-gradient(90deg, #ff7043 0%, #ff8a65 100%) !important;
}
.stForm {
    background: #ffffffcc;
    padding: 20px 30px;
    border-radius: 15px;
    box-shadow: 0px 8px 24px rgba(0, 77, 64, 0.3);
    max-width: 700px;
    margin: auto;
}
.stSuccess {
    font-size: 22px !important;
    font-weight: 600 !important;
    text-align: center !important;
    color: #2e7d32 !important;
    margin-top: 20px !important;
}
</style>
""", unsafe_allow_html=True)

st.title("DFA Designer & Visualizer")

with st.form("dfa_form"):
    states = st.text_input("States (comma separated)", "A,B")
    alphabet = st.text_input("Alphabet (comma separated)", "0,1")
    start_state = st.text_input("Start State", "A")
    accept_states = st.text_input("Accept States (comma separated)", "B")
    transitions_input = st.text_area("Transitions (one per line: src,symbol,dst)", "A,0,A\nA,1,B\nB,0,B\nB,1,A")
    user_string = st.text_input("Test String", "")
    submit = st.form_submit_button("Visualize and Test DFA")

if submit:
    state_list = [s.strip() for s in states.split(",")]
    alphabet_list = [a.strip() for a in alphabet.split(",")]
    accept_states_list = [a.strip() for a in accept_states.split(",")]
    transitions = {}
    for line in transitions_input.strip().split("\n"):
        src, sym, dst = [x.strip() for x in line.split(",")]
        transitions[(src, sym)] = dst

    dfa = DFA(state_list, alphabet_list, transitions, start_state.strip(), set(accept_states_list))
    accepted = dfa.run(user_string)

    visualize_dfa(state_list, alphabet_list, transitions, start_state.strip(), accept_states_list)
    st.success(f"Result: {'Accepted' if accepted else 'Rejected'} for input '{user_string}'")

