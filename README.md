# Student Performance Analysis

Form 3 Computing practical (Part 3, Question 1): a Python program that analyses
students' test scores in Mathematics, English and Science.

## What it does

1. Asks how many students to enter (at least 5), then takes each student's name
   and score (0 to 100) in Mathematics, English and Science. Empty names,
   non-numbers and scores outside 0 to 100 are rejected and asked again.
2. Stores the data in a list of dictionaries, one per student.
3. Works out each student's total, average and grade:
   A 90-100, B 80-89, C 70-79, D 60-69, F below 60.
4. Prints a formatted report: name, each subject score, total, average, grade
   and performance status.
5. Shows the student with the highest average, the student with the lowest
   average, and the subjects with the highest and lowest averages across all
   students. If there is a tie, all tied names are shown.

### Performance status

The question lists the statuses (Excellent, Good, Average, Poor) but not their
ranges, so they follow the grade:

| Grade | Status    |
|-------|-----------|
| A     | Excellent |
| B     | Good      |
| C, D  | Average   |
| F     | Poor      |

## How to run

Needs Python 3 only (no extra libraries).

```
python3 STUDENTANALYSIS.py
```

On Windows you may need `python STUDENTANALYSIS.py` or `py STUDENTANALYSIS.py`.

## Before submitting

Replace the two placeholder comments at the top of `STUDENTANALYSIS.py` with
your full name and index number, and save the file in the folder created on
the desktop, as the paper asks.
