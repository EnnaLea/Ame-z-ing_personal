*This project has been created as part of the 42 curriculum by ealiman.*


# Description
Random maze generator with Backtracking and Kruskal algorithms.
Support "42" pattern, esadecimal output, BFS solver and
ASCII visualization.
This project can also be used as a package.

## Instructions
Through the bash run:
	- make install
	- make run
	- make clean
	- make lint (run flake8 and mypy)
	- make lint-strict (run flake8 and mypy in strict mode)

## Configuration
Must written in config.txt:
	WIDTH=20
	HEIGHT=15
	ENTRY=0,0
	EXIT=19,14
	OUTPUT_FILE=maze.txt
	PERFECT=True
	SEED=42
	ALGORITHM=backtracking # or kruskal

This is the file the program will look for the setup for the maze setup.


## Algorithms
To complete this project we have used the Graph Theory which is a model that
describe relationship between entities, G=(V, E).

There are different ways to generate a maze but the project request the use
of the SPANNING TREE.
A spanning tree connect all the verteces of the graph with one only one subgraph
that contains just the verteces connected through only one path.
The algorithms used to solve the random maze are:
Recursive Backtracking and Kruskal.

### Recursive Backtracking
It's the simpliest algorithm to implement that use recursive routine.
Using DSF (Depth-First Search) can have disavantage, the search can surpass the maximum
depth of the stack. A solution to this problem can be implementing a explicit stack
that can grow without creating problems.


