import streamlit as st

st.set_page_config(
    page_title="BattleGrid AI",
    page_icon="❌",
    layout="centered"
)

st.title("❌ BattleGrid AI")
st.subheader("Unbeatable Tic-Tac-Toe")

# Initialize board
if "board" not in st.session_state:
    st.session_state.board = [""] * 9

board = st.session_state.board

# Winning combinations
wins = [
    [0,1,2], [3,4,5], [6,7,8],
    [0,3,6], [1,4,7], [2,5,8],
    [0,4,8], [2,4,6]
]

def check_winner(board):
    for combo in wins:
        a, b, c = combo
        if board[a] != "" and board[a] == board[b] == board[c]:
            return board[a]
    return None

def board_full(board):
    return "" not in board
def minimax(board, is_maximizing):

    winner = check_winner(board)

    if winner == "O":
        return 1

    if winner == "X":
        return -1

    if board_full(board):
        return 0

    if is_maximizing:

        best_score = -100

        for i in range(9):

            if board[i] == "":
                board[i] = "O"

                score = minimax(board, False)

                board[i] = ""

                best_score = max(score, best_score)

        return best_score

    else:

        best_score = 100

        for i in range(9):

            if board[i] == "":
                board[i] = "X"

                score = minimax(board, True)

                board[i] = ""

                best_score = min(score, best_score)

        return best_score


def ai_move(board):

    best_score = -100
    move = None

    for i in range(9):

        if board[i] == "":

            board[i] = "O"

            score = minimax(board, False)

            board[i] = ""

            if score > best_score:
                best_score = score
                move = i

    if move is not None:
        board[move] = "O"
# Display board
for row in range(3):
    cols = st.columns(3)

    for col in range(3):
        idx = row * 3 + col

        with cols[col]:
            if st.button(
                board[idx] if board[idx] else " ",
                key=idx,
                use_container_width=True
            ):

                if board[idx] == "":
                    board[idx] = "X"

                    if not check_winner(board) and not board_full(board):
                        ai_move(board)

                    st.rerun()

winner = check_winner(board)

if winner == "X":
    st.success("🎉 You win!")

elif winner == "O":
    st.error("🤖 AI wins!")

elif board_full(board):
    st.info("It's a draw!")

if st.button("🔄 Restart Game"):
    st.session_state.board = [""] * 9
    st.rerun()