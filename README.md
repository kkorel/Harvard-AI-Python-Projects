# CS50 AI Projects

This repository contains a set of projects I completed while working through Harvard's
*CS50's Introduction to Artificial Intelligence with Python* (CS50 AI) as self-study,
independent of my coursework at Imperial College London.

CS50 AI is structured as a series of independent projects, one for each area of AI it
covers: search, knowledge representation, uncertainty, optimization, machine learning,
neural networks, and natural language processing. For each project the course provides
a set of starter files (support modules, datasets, GUI runners) and asks you to complete
a small number of specific functions.

This repo holds only the files I personally wrote or completed for each project. It does
not include the rest of the CS50 distribution: support modules such as `logic.py` and
`crossword.py`, datasets, GUI runners such as `runner.py`, or image/font assets. Because
of that, most of these projects will not run standalone as-is; a few files
(`tictactoe.py`, `minesweeper.py`, `nim.py`) don't even define a `__main__` block, since
they are meant to be imported by a `runner.py` or `play.py` from the course that isn't
included here. I've noted what each project depends on below.

## Projects

### tictactoe
Minimax game-playing AI for Tic-Tac-Toe. Implements `player()`, `actions()`, `result()`,
`winner()`, `terminal()`, `utility()`, and a recursive `minimax()` that searches the full
game tree via `max_value()`/`min_value()`. Meant to be driven by the course's Pygame
`runner.py`, which isn't included here.

### degrees
Finds the "degrees of separation" between two actors by breadth-first search over a
graph where actors are nodes and shared movies are edges, using the `Node` and
`QueueFrontier` classes defined in `util.py`. Run with `python degrees.py [directory]`;
needs the course's `people.csv`, `movies.csv`, and `stars.csv` in that directory (not
included).

### knights
Propositional logic solver for four "knights and knaves" puzzles, encoded with
`And`/`Or`/`Not`/`Implication` and solved by model checking. Depends on the course's
`logic.py`, which isn't included here.

### minesweeper
Knowledge-based Minesweeper AI. Board knowledge is represented as a set of `Sentence`
objects (a set of cells plus how many of them are mines); the AI infers new sentences by
comparing subsets of existing ones and marks cells safe or mined as inferences allow.
Meant to be driven by the course's Pygame `runner.py`, which isn't included here.

### pagerank
Computes PageRank for a small corpus of HTML pages two ways: by sampling a random
surfer through a Markov chain (`sample_pagerank`, n = 10000 samples) and by iterating
the PageRank formula to convergence (`iterate_pagerank`). Run with
`python pagerank.py corpus`.

### heredity
Bayesian network inference over a family tree. Computes the joint probability of a given
assignment of gene counts and trait expression across everyone in the family, accounting
for inheritance from parents and a mutation rate, then normalizes the results into a
probability distribution for each person. Run with `python heredity.py data.csv`.

### crossword
Solves crossword puzzles as a constraint satisfaction problem: enforces node consistency
(word length) and arc consistency (`revise`/`ac3`), then runs backtracking search using
the minimum-remaining-values and degree heuristics for variable ordering and a
least-constraining-value heuristic for domain ordering. Depends on the course's
`crossword.py`, which isn't included here. Run with
`python generate.py structure words [output.png]`.

### shopping
Trains a k-nearest-neighbors classifier (k=1, via scikit-learn) on online shopping
session data to predict whether a visit results in a purchase, then reports sensitivity
and specificity on a held-out test split. Run with `python shopping.py shopping.csv`
(dataset not included).

### nim
Q-learning agent that learns to play Nim through self-play. Trains a table mapping
`(state, action)` pairs to Q-values over `n` games, then can play against a human using
an epsilon-greedy policy during training and a greedy policy afterwards. Has no CLI entry
point in this file; meant to be driven by a small script (from the course) that calls
`train()` and `play()`.

### traffic
Convolutional neural network (TensorFlow/Keras) that classifies German traffic sign
images (GTSRB dataset, 43 categories). Loads and resizes images with OpenCV and trains a
conv/pool/dense/dropout stack. Run with `python traffic.py data_directory [model.h5]`;
needs the GTSRB dataset, which isn't included here. My notes from tuning the network
architecture are in `traffic/README.md`.

### parser
Parses English sentences using a small hand-written context-free grammar via NLTK's
`ChartParser`, then extracts noun-phrase chunks from the resulting parse trees. Run with
`python parser.py` (or pass a filename as an argument). Requires `nltk`.

### attention
Visualizes self-attention in BERT (`bert-base-uncased`, via Hugging Face `transformers`
and TensorFlow). Fills in a `[MASK]` token in a sentence with the model's top 3
predictions and renders a grayscale attention-score diagram for every layer and head.
Requires `tensorflow`, `transformers`, and `Pillow`, and a font file at
`assets/fonts/OpenSans-Regular.ttf`, which isn't included here.

## Repository layout

Each project lives in its own top-level folder:

```
attention/
crossword/
degrees/
heredity/
knights/
minesweeper/
nim/
pagerank/
parser/
shopping/
tictactoe/
traffic/
```
