# Sudoku Generator and Puzzle Creator
# Purpose: Generate a complete Sudoku grid, then remove cells based on difficulty while ensuring a unique solution.

import random
import copy

GRID_SIZE = 9
SUBGRID_SIZE = 3

def is_valid(grid, row, col, num):
	"""
	Checks if placing num at grid[row][col] is valid according to Sudoku rules.
	"""
	# Check row and column
	for i in range(GRID_SIZE):
		if grid[row][i] == num or grid[i][col] == num:
			return False
	# Check subgrid
	start_row = row - row % SUBGRID_SIZE
	start_col = col - col % SUBGRID_SIZE
	for i in range(SUBGRID_SIZE):
		for j in range(SUBGRID_SIZE):
			if grid[start_row + i][start_col + j] == num:
				return False
	return True

def generate_full_grid():
	"""
	Generates a complete, valid Sudoku grid using backtracking.
	Returns a 2D list representing the grid.
	"""
	def fill_grid(grid):
		for row in range(GRID_SIZE):
			for col in range(GRID_SIZE):
				if grid[row][col] == 0:
					nums = list(range(1, GRID_SIZE + 1))
					random.shuffle(nums)
					for num in nums:
						if is_valid(grid, row, col, num):
							grid[row][col] = num
							if fill_grid(grid):
								return True
							grid[row][col] = 0
					return False
		return True

	grid = [[0 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
	fill_grid(grid)
	return grid

def print_grid(grid):
	"""Prints the Sudoku grid in a readable format."""
	for i, row in enumerate(grid):
		row_str = ""
		for j, num in enumerate(row):
			cell = str(num) if num != 0 else '.'
			row_str += cell + " "
			if (j + 1) % SUBGRID_SIZE == 0 and j < GRID_SIZE - 1:
				row_str += "| "
		print(row_str.strip())
		if (i + 1) % SUBGRID_SIZE == 0 and i < GRID_SIZE - 1:
			print("-" * (GRID_SIZE * 2 - 1 + 2 * (SUBGRID_SIZE - 1)))

def solve(grid):
	"""
	Solves the Sudoku puzzle using backtracking.
	Returns True if a solution is found, modifies grid in-place.
	"""
	for row in range(GRID_SIZE):
		for col in range(GRID_SIZE):
			if grid[row][col] == 0:
				for num in range(1, GRID_SIZE + 1):
					if is_valid(grid, row, col, num):
						grid[row][col] = num
						if solve(grid):
							return True
						grid[row][col] = 0
				return False
	return True

def count_solutions(grid):
	"""
	Counts the number of solutions for a given grid.
	Returns the count (should be 1 for a unique solution).
	"""
	count = 0
	def backtrack(grid):
		nonlocal count
		for row in range(GRID_SIZE):
			for col in range(GRID_SIZE):
				if grid[row][col] == 0:
					for num in range(1, GRID_SIZE + 1):
						if is_valid(grid, row, col, num):
							grid[row][col] = num
							backtrack(grid)
							grid[row][col] = 0
					return
		count += 1
	backtrack(copy.deepcopy(grid))
	return count

def remove_cells(grid, difficulty):
	"""
	Removes cells from the grid based on difficulty, ensuring a unique solution remains.
	Difficulty: 'easy', 'medium', 'hard'.
	Returns the puzzle grid.
	"""
	# Set number of cells to remove based on difficulty
	difficulty_map = {
		'easy': 35,
		'medium': 45,
		'hard': 55
	}
	cells_to_remove = difficulty_map.get(difficulty, 45)
	puzzle = copy.deepcopy(grid)
	attempts = cells_to_remove
	while attempts > 0:
		row = random.randint(0, GRID_SIZE - 1)
		col = random.randint(0, GRID_SIZE - 1)
		if puzzle[row][col] != 0:
			backup = puzzle[row][col]
			puzzle[row][col] = 0
			# Check if puzzle still has a unique solution
			if count_solutions(puzzle) != 1:
				puzzle[row][col] = backup
			else:
				attempts -= 1
	return puzzle

def main():
	"""
	Main function to generate and print a Sudoku puzzle based on difficulty.
	"""
	difficulty = input("Enter difficulty (easy, medium, hard): ").strip().lower()
	print("Generating full Sudoku grid...")
	full_grid = generate_full_grid()
	print("\nFull Grid:")
	print_grid(full_grid)
	print(f"\nCreating puzzle with difficulty: {difficulty}")
	puzzle = remove_cells(full_grid, difficulty)
	print("\nPuzzle:")
	print_grid(puzzle)

if __name__ == "__main__":
	main()
