import streamlit as st
import pandas as pd     
st.title("PUZZLE SOLVER APP")
st.write("This app helps you solve puzzles by providing hints and solutions.")
# Phase 1 : INPUT PUZZLE DETAILS
st.subheader("Phase 1 : INPUT PUZZLE DETAILS")  
puzzle_type = st.selectbox("Select the type of puzzle:", ["Sudoku", "Crossword", "Jigsaw"])
difficulty_level = st.selectbox("Select difficulty level:", ["Easy", "Medium", "Hard"])     
# Phase 2 : PROVIDE HINTS
st.subheader("Phase 2 : PROVIDE HINTS")
if st.button("Get Hints"):  
    if puzzle_type == "Sudoku":
        hints = "Try filling in the rows and columns with the least numbers first."
    elif puzzle_type == "Crossword":
        hints = "Focus on the longer words first to get more letters filled in."
    else:  # Jigsaw
        hints = "Start by assembling the edge pieces to form the border."
    st.write(f"Hints for {puzzle_type} ({difficulty_level}): {hints}")
# Phase 3 : DISPLAY SOLUTION
st.subheader("Phase 3 : DISPLAY SOLUTION")
if st.button("Show Solution"):  
    if puzzle_type == "Sudoku":
        solution = "Refer to the Sudoku solution guide for step-by-step solving techniques."
    elif puzzle_type == "Crossword":
        solution = "Check the crossword answers section in the puzzle book."
    else:  # Jigsaw
        solution = "Use the reference image provided with the jigsaw puzzle."
    st.write(f"Solution for {puzzle_type} ({difficulty_level}): {solution}")
# Phase 4 : PUZZLE STATISTICS
st.subheader("Phase 4 : PUZZLE STATISTICS")
puzzle_stats = {
    "Puzzle Type": ["Sudoku", "Crossword", "Jigsaw"],
    "Average Completion Time (mins)": [15, 30, 45],
    "Number of Puzzles Solved": [120, 85, 60]
}
stats_df = pd.DataFrame(puzzle_stats)
st.table(stats_df)
st.write("Refer to the table above for average completion times and number of puzzles solved.")
