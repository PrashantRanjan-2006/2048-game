const SIZE = 4;
const BEST_SCORE_KEY = "2048-best-score";

const boardElement = document.querySelector("#board");
const scoreElement = document.querySelector("#score");
const bestElement = document.querySelector("#best");
const undoButton = document.querySelector("#undo");
const overlay = document.querySelector("#overlay");
const dialogTitle = document.querySelector("#dialog-title");
const dialogMessage = document.querySelector("#dialog-message");
const dialogActions = document.querySelector("#dialog-actions");

let board;
let score = 0;
let best = Number(localStorage.getItem(BEST_SCORE_KEY)) || 0;
let undoState = null;
let hasWon = false;
let activeDialog = null;
let touchStart = null;

function emptyBoard() {
  return Array.from({ length: SIZE }, () => Array(SIZE).fill(0));
}

function addRandomTile() {
  const empty = [];
  for (let row = 0; row < SIZE; row += 1) {
    for (let col = 0; col < SIZE; col += 1) {
      if (board[row][col] === 0) empty.push([row, col]);
    }
  }
  if (!empty.length) return;

  const [row, col] = empty[Math.floor(Math.random() * empty.length)];
  board[row][col] = Math.random() < 0.75 ? 2 : 4;
}

function newGame() {
  board = emptyBoard();
  score = 0;
  undoState = null;
  hasWon = false;
  closeDialog();
  addRandomTile();
  addRandomTile();
  render();
}

function linePositions(direction, line) {
  if (direction === "left") {
    return Array.from({ length: SIZE }, (_, index) => [line, index]);
  }
  if (direction === "right") {
    return Array.from({ length: SIZE }, (_, index) => [line, SIZE - 1 - index]);
  }
  if (direction === "up") {
    return Array.from({ length: SIZE }, (_, index) => [index, line]);
  }
  return Array.from({ length: SIZE }, (_, index) => [SIZE - 1 - index, line]);
}

function move(direction) {
  if (activeDialog) return;

  const previousBoard = board.map((row) => row.slice());
  const previousScore = score;
  let gained = 0;

  for (let line = 0; line < SIZE; line += 1) {
    const positions = linePositions(direction, line);
    const values = positions.map(([row, col]) => board[row][col]).filter(Boolean);
    const merged = [];

    for (let index = 0; index < values.length; index += 1) {
      if (values[index] === values[index + 1]) {
        const value = values[index] * 2;
        merged.push(value);
        gained += value;
        index += 1;
      } else {
        merged.push(values[index]);
      }
    }

    positions.forEach(([row, col], index) => {
      board[row][col] = merged[index] || 0;
    });
  }

  const changed = board.some((row, rowIndex) =>
    row.some((value, colIndex) => value !== previousBoard[rowIndex][colIndex]),
  );
  if (!changed) return;

  undoState = { board: previousBoard, score: previousScore };
  score += gained;
  if (score > best) {
    best = score;
    localStorage.setItem(BEST_SCORE_KEY, String(best));
  }
  addRandomTile();

  if (!hasWon && board.some((row) => row.some((value) => value >= 2048))) {
    hasWon = true;
    showDialog("Excellent!", "You reached 2048.", [
      { label: "Continue", action: closeDialog },
      { label: "New game", action: newGame, light: true },
    ]);
  } else if (!canMove()) {
    showDialog("Game over", `Final score: ${score}`, [
      { label: "Play again", action: newGame },
    ]);
  }

  render();
}

function canMove() {
  for (let row = 0; row < SIZE; row += 1) {
    for (let col = 0; col < SIZE; col += 1) {
      if (board[row][col] === 0) return true;
      if (row + 1 < SIZE && board[row][col] === board[row + 1][col]) return true;
      if (col + 1 < SIZE && board[row][col] === board[row][col + 1]) return true;
    }
  }
  return false;
}

function undo() {
  if (!undoState || activeDialog) return;
  board = undoState.board;
  score = undoState.score;
  undoState = null;
  render();
}

function showDialog(title, message, actions) {
  activeDialog = true;
  dialogTitle.textContent = title;
  dialogMessage.textContent = message;
  dialogActions.replaceChildren();

  actions.forEach(({ label, action, light }) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = light ? "button button-light" : "button";
    button.textContent = label;
    button.addEventListener("click", action, { once: true });
    dialogActions.append(button);
  });

  overlay.hidden = false;
}

function closeDialog() {
  activeDialog = null;
  overlay.hidden = true;
  undoButton.disabled = !undoState;
}

function render() {
  const cells = [];
  board.forEach((row) => {
    row.forEach((value) => {
      const cell = document.createElement("div");
      cell.className = "cell";
      cell.setAttribute("role", "gridcell");
      cell.setAttribute("aria-label", value ? String(value) : "Empty");

      if (value) {
        const tile = document.createElement("span");
        const tileClass = value <= 2048 ? `tile-${value}` : "tile-super";
        const digitClass = value >= 1024 ? "tiny-number" : value >= 128 ? "small-number" : "";
        tile.className = `tile ${tileClass} ${digitClass}`.trim();
        tile.textContent = String(value);
        cell.append(tile);
      }
      cells.push(cell);
    });
  });

  boardElement.replaceChildren(...cells);
  scoreElement.textContent = String(score);
  bestElement.textContent = String(best);
  undoButton.disabled = !undoState || Boolean(activeDialog);
}

document.querySelector("#new-game").addEventListener("click", newGame);
undoButton.addEventListener("click", undo);

window.addEventListener("keydown", (event) => {
  if (event.altKey || event.ctrlKey || event.metaKey) return;
  const key = event.key.toLowerCase();
  const directions = {
    arrowleft: "left",
    a: "left",
    arrowright: "right",
    d: "right",
    arrowup: "up",
    w: "up",
    arrowdown: "down",
    s: "down",
  };
  if (!directions[key]) return;
  event.preventDefault();
  move(directions[key]);
});

boardElement.addEventListener("pointerdown", (event) => {
  touchStart = [event.clientX, event.clientY];
});

boardElement.addEventListener("pointerup", (event) => {
  if (!touchStart) return;
  const deltaX = event.clientX - touchStart[0];
  const deltaY = event.clientY - touchStart[1];
  touchStart = null;
  if (Math.max(Math.abs(deltaX), Math.abs(deltaY)) < 24) return;
  move(Math.abs(deltaX) > Math.abs(deltaY)
    ? (deltaX > 0 ? "right" : "left")
    : (deltaY > 0 ? "down" : "up"));
});

boardElement.addEventListener("pointercancel", () => {
  touchStart = null;
});

newGame();
