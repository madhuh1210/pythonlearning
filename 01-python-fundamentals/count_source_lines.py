
"""
PYTHON FUNDAMENTALS
TOPIC 1: GETTING STARTED
CHALLENGE 1: COUNT THE NUMBER OF LINES IN YOUR OWN SOURCE CODE

------------------------------------------------------------
PROBLEM STATEMENT
------------------------------------------------------------

Write a Python program that reads its own source file and
prints the total number of lines present in that file.

Hint: Use open() to open the file.

------------------------------------------------------------
CONCEPTS USED
------------------------------------------------------------

1. __file__
   - A special built-in variable in Python.
   - It stores the path of the current Python file.
   - It allows a program to identify its own source file.

2. open()
   - Used to open a file.
   - Syntax: open(filename, mode)
   - "r" means read mode.

3. readlines()
   - Reads all lines from a file.
   - Returns the lines as a list of strings.
   - Each line becomes one element in the list.

4. len()
   - Returns the number of elements in a list.
   - Here, it gives the total number of lines.

5. close()
   - Closes the opened file.
   - It is good practice to close files after using them.

------------------------------------------------------------
SOLUTION
------------------------------------------------------------
"""

# Open the current Python file in read mode
file = open(__file__, "r")

# Read all lines and store them in a list
lines = file.readlines()

# Count the number of lines in the list
total_lines = len(lines)

# Display the total line count
print("Total lines:", total_lines)

# Close the file
file.close()


"""
------------------------------------------------------------
HOW DOES THE CODE WORK?
------------------------------------------------------------

STEP 1:
file = open(__file__, "r")

- __file__ refers to this exact Python file.
- "r" opens the file in read mode.
- The file object is stored in the variable 'file'.

STEP 2:
lines = file.readlines()

- Reads the entire source code file.
- Stores every line as an individual element in a list.

For example, if the file contains:

print("Hello")
a = 10
b = 20

The list will contain:

['print("Hello")\\n', 'a = 10\\n', 'b = 20']

STEP 3:
total_lines = len(lines)

- len() counts the elements in the list.
- Since each element represents a line, it gives the
  total number of lines in the source file.

STEP 4:
print("Total lines:", total_lines)

- Displays the number of lines.

STEP 5:
file.close()

- Closes the file after reading it.

------------------------------------------------------------
IMPORTANT OBSERVATION
------------------------------------------------------------

The program counts ALL lines in its own source file.

This includes:
- The print statements.
- The file-opening statement.
- The readlines() statement.
- The counting statement.
- The file-closing statement.
- Comments and blank lines.

It does not count only the lines executed before readlines().
It reads the complete saved source file.

------------------------------------------------------------
PRACTICAL APPLICATIONS
------------------------------------------------------------

1. PROJECT SIZE ANALYSIS
   Helps developers understand how large individual source
   files are in a project.

2. CODE MAINTENANCE
   Very large files can be reviewed to check whether their
   responsibilities should be divided into smaller files.

3. PROJECT STATISTICS
   Helps track how a codebase grows over time.

4. AUTOMATED CODE REPORTS
   Line counts can be collected across multiple files in
   larger software projects.

NOTE:
Line count alone does not measure code quality.
A program with more lines is not necessarily better.

------------------------------------------------------------
IMPORTANT NOTE
------------------------------------------------------------

__file__ works when the program is saved and executed as
a Python file (.py).

It may not work directly in an interactive Python shell
or some notebook environments.

------------------------------------------------------------
END OF PROGRAM
------------------------------------------------------------
