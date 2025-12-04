
# Constraint Satisfaction Problems (CSP) – Project Overview

This project implements **Constraint Satisfaction Problem (CSP)** solvers for two separate real-world scenarios:

1. **Placing Sculptures into Rooms**
2. **Scheduling University Exams**

The project demonstrates how different CSP algorithms perform on each problem, including enhancements such as MCV, LCV, Forward Checking, and MVE.

---

# 1. What is a CSP?

A **Constraint Satisfaction Problem (CSP)** consists of:

* **Variables** → Items we want to assign values to
* **Domains** → Possible values for each variable
* **Constraints** → Rules that determine which assignments are valid

A solution to a CSP is an assignment of values to all variables that **satisfies all constraints**.

In this project, we solve two CSP models.

---

# 2. Problem 1 – Sculpture Placement

### Problem Description

A museum must place sculptures (S1, S2, S3, S4) into rooms (A, B, C).
Each sculpture has constraints based on:

* **Room capacity**
* **Compatibility rules**
* **Unique room restrictions**

### **Variables**

```
S1, S2, S3, S4
```

### **Domains**

```
{A, B, C}
```

### **Constraints**

* No room holds more than 2 sculptures
* S1 and S2 cannot be in the same room
* S3 must be placed in room C
* S4 must be placed in room A or B

These constraints are implemented as CSP **factor functions**.

---

# 3. Problem 2 – Exam Scheduling

### Problem Description

Schedule five university exams (CS401 – CS405) into allowed timeslots such that:

* No conflicting courses overlap
* Some courses must be scheduled on allowed days only
* Large courses must be in Main Hall
* CS401 and CS402 must be separated
* CS405 must be isolated on its day

### **Variables**

```
CS401, CS402, CS403, CS404, CS405
```

### **Domains Example**

```
CS401 → ['1M', '2M', '3M', '4M']
CS403 → ['1M', '1S', '3M', '3S']
CS405 → ['4M', '4S']
```

### **Constraints**

* CS401, CS402, CS404 → must be held on different days
* CS403 allowed only on Day 1 or 3
* CS405 allowed only on Day 4 and must be alone
* CS401 and CS402 ≥ 1 day apart

The constraints are handled using **factor functions** with helper functions like `day_of(slot)`.

---

# 4. CSP Algorithms Implemented

This project tests multiple CSP strategies.

---

## 4.1 Simple Backtracking

The baseline solver:

1. Pick the next unassigned variable
2. Try each value in its domain
3. Check constraints
4. Recurse
5. Backtrack if invalid

✔ Easy to implement
✖ Extremely slow without enhancements

---

## 4.2 MCV (Minimum Remaining Values)

Also known as **Most Constrained Variable**.

Selects the variable with the **fewest possible remaining legal values**.

✔ Reduces dead-ends
✔ Speeds up search significantly

---

## 4.3 LCV (Least Constraining Value)

For a chosen variable, values are sorted by how much they restrict future variables.

✔ Helps preserve maximum flexibility
✔ Works best when paired with MCV

---

## 4.4 Forward Checking

Before making a final assignment:

* Look ahead to remove values from neighbors’ domains that violate constraints
* If any domain becomes empty → immediate backtrack

✔ Detects conflicts early
✔ Reduces wasted search steps

---

## 4.5 MVE (Max-Value Elimination)

A custom heuristic designed to:

* Choose the value that eliminates the **fewest** values in other domains
* Similar to LCV but applied differently
* Helps avoid partial assignments that create future dead-ends

---

# 5. Project Structure

```
/Constraint-Satisfaction-Problems/
│
├── problem1.py                 # Sculpture CSP model
├── problem2.py                 # Exam scheduling CSP model
│
├── backtrack_simple.py         # Plain backtracking
├── backtrack_mcv_lcv.py        # Backtracking + MCV + LCV
├── backtrack_forward_check.py  # Backtracking + Forward Checking
├── backtrack_mve.py            # Max Value Elimination solver
│
└── README.md                   # This document
```