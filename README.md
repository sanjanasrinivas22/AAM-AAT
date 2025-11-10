
# Movie Ranking Similarity using Kendall’s Tau

## Overview
This project measures the similarity or dissimilarity between two people's movie rankings using the Kendall’s Tau correlation coefficient.  
Given two sets of rankings for `n` movies from Person A and Person B, the system computes how closely their preferences align.

---

## Problem Statement
Two people, say A and B, rank *n* movies by assigning distinct numbers from 1 to *n*.  
They are said to have similar tastes if the relative order of their rankings is the same.

Example:
- If A ranks `P < Q`, and B also ranks `P < Q`, the pair is concordant.
- If A ranks `P < Q`, but B ranks `P > Q`, the pair is discordant.

The goal is to:
- Quantify similarity between rankings.
- Efficiently compute Kendall’s Tau correlation coefficient.

---

## Methodology

### 1. Input Collection
- Display a list of movies.
- Two users (Person A and Person B) enter rankings from 1 to N (no duplicates).

### 2. Rank Pair Preparation
- Combine the rankings into `(A[i], B[i])` pairs.
- Sort pairs according to Person A’s rankings.

### 3. Concordant and Discordant Pair Identification
- Check all possible movie pairs.
- If both users maintain the same relative order → concordant.
- If order is reversed → discordant.
- A Merge Sort–based inversion count is used to efficiently calculate discordant pairs in O(n log n).

### 4. Kendall’s Tau Calculation
\[
T = \frac{n(n-1)}{2}
\]  
\[
\tau = \frac{C - D}{T}
\]  
where  
- C = Concordant pairs  
- D = Discordant pairs  

### 5. Output
- Show both users’ ranked movie lists.
- Display:
  - Number of concordant and discordant pairs  
  - Similarity Percentage  
  - Dissimilarity Percentage  
  - Kendall’s Tau Value  
- Print whether rankings are similar or not.

---

## Algorithm Implementation (Python)

```python
def mergeSortAndCount(arr, left, right, discordantPairs):
    if left >= right:
        return 0
    mid = (left + right) // 2
    inversions = mergeSortAndCount(arr, left, mid, discordantPairs)
    inversions += mergeSortAndCount(arr, mid + 1, right, discordantPairs)
    inversions += mergeAndCount(arr, left, mid, right, discordantPairs)
    return inversions

def mergeAndCount(arr, left, mid, right, discordantPairs):
    left_arr = arr[left:mid+1]
    right_arr = arr[mid+1:right+1]
    i = j = 0
    k = left
    inversions = 0

    while i < len(left_arr) and j < len(right_arr):
        if left_arr[i] <= right_arr[j]:
            arr[k] = left_arr[i]
            i += 1
        else:
            arr[k] = right_arr[j]
            inversions += (len(left_arr) - i)
            discordantPairs.append((left_arr[i:], right_arr[j]))
            j += 1
        k += 1

    while i < len(left_arr):
        arr[k] = left_arr[i]
        i += 1
        k += 1
    while j < len(right_arr):
        arr[k] = right_arr[j]
        j += 1
        k += 1

    return inversions

def kendallTau(A, B):
    n = len(A)
    rankPairs = [(A[i], B[i]) for i in range(n)]
    rankPairs.sort(key=lambda x: x[0])
    bRanks = [pair[1] for pair in rankPairs]
    discordantPairs = []

    inversions = mergeSortAndCount(bRanks, 0, n - 1, discordantPairs)
    totalPairs = n * (n - 1) / 2
    concordantPairs = totalPairs - inversions
    tau = (concordantPairs - inversions) / totalPairs

    print("\n--- RESULTS ---")
    print(f"Total pairs: {int(totalPairs)}")
    print(f"Concordant pairs: {int(concordantPairs)}")
    print(f"Discordant pairs: {int(inversions)}")
    print(f"Kendall’s Tau: {tau:.3f}")
    print(f"Similarity: {((tau + 1)/2)*100:.2f}%")
    print(f"Dissimilarity: {(1 - ((tau + 1)/2))*100:.2f}%")

    return tau
````

---

## How to Run

### 1. Prerequisites

* Python 3.8 or above
* No additional libraries required (pure Python)

### 2. Setup

```bash
# Clone the repository
git clone https://github.com/<your-username>/movie-ranking-similarity.git
cd movie-ranking-similarity

# Run the program
python main.py
```

### 3. Example Input

```
Enter number of movies: 5
Enter Person A's rankings (space separated): 1 2 3 4 5
Enter Person B's rankings (space separated): 2 1 3 5 4
```

### 4. Example Output

```
--- RESULTS ---
Total pairs: 10
Concordant pairs: 8
Discordant pairs: 2
Kendall’s Tau: 0.6
Similarity: 80.00%
Dissimilarity: 20.00%
```

Conclusion: Rankings are moderately similar.

---

## Results

* Efficient calculation using Merge Sort (O(n log n))
* Works for large ranking lists
* Provides clear and interpretable similarity measures

---

## Comparison with Existing Work

| Approach                  | Time Complexity | Description                                           |
| ------------------------- | --------------- | ----------------------------------------------------- |
| Naive pairwise comparison | O(n²)           | Compares every possible pair directly                 |
| Merge Sort (This Project) | O(n log n)      | Efficient inversion counting to find discordant pairs |

---

## References

* Kendall, M. G. (1938). *A New Measure of Rank Correlation.* Biometrika, 30(1–2), 81–93.
* Kendall, M. G., & Gibbons, J. D. (1990). *Rank Correlation Methods (5th ed.)*. Oxford University Press.
* Abdi, H. (2007). *The Kendall Rank Correlation Coefficient.* In *Encyclopedia of Measurement and Statistics*. Sage Publications.
* Li, S., Yu, J., & Zhou, D. (2017). *Improved Kendall's Tau for Rank Correlation Coefficient in Big Data Applications.* IEEE Big Data.
* Wikipedia: *Kendall Rank Correlation Coefficient.*

---

## Acknowledgements

Developed by **Team AAM AAT**
BMS College of Engineering (2025)

---

## Future Enhancements

* GUI for movie selection and ranking input
* Comparison of Kendall’s Tau with Spearman’s Rank Correlation
* Visualization of ranking agreement using charts



**“Similarity in choices reflects similarity in minds.”**


# Movie Ranking Similarity using Kendall’s Tau

## Overview
This project measures the similarity or dissimilarity between two people's movie rankings using the Kendall’s Tau correlation coefficient.  
Given two sets of rankings for `n` movies from Person A and Person B, the system computes how closely their preferences align.

---

## Problem Statement
Two people, say A and B, rank *n* movies by assigning distinct numbers from 1 to *n*.  
They are said to have similar tastes if the relative order of their rankings is the same.

Example:
- If A ranks `P < Q`, and B also ranks `P < Q`, the pair is concordant.
- If A ranks `P < Q`, but B ranks `P > Q`, the pair is discordant.

The goal is to:
- Quantify similarity between rankings.
- Efficiently compute Kendall’s Tau correlation coefficient.

---

## Methodology

### 1. Input Collection
- Display a list of movies.
- Two users (Person A and Person B) enter rankings from 1 to N (no duplicates).

### 2. Rank Pair Preparation
- Combine the rankings into `(A[i], B[i])` pairs.
- Sort pairs according to Person A’s rankings.

### 3. Concordant and Discordant Pair Identification
- Check all possible movie pairs.
- If both users maintain the same relative order → concordant.
- If order is reversed → discordant.
- A Merge Sort–based inversion count is used to efficiently calculate discordant pairs in O(n log n).

### 4. Kendall’s Tau Calculation
\[
T = \frac{n(n-1)}{2}
\]  
\[
\tau = \frac{C - D}{T}
\]  
where  
- C = Concordant pairs  
- D = Discordant pairs  

### 5. Output
- Show both users’ ranked movie lists.
- Display:
  - Number of concordant and discordant pairs  
  - Similarity Percentage  
  - Dissimilarity Percentage  
  - Kendall’s Tau Value  
- Print whether rankings are similar or not.

---

## Algorithm Implementation (Python)

```python
def mergeSortAndCount(arr, left, right, discordantPairs):
    if left >= right:
        return 0
    mid = (left + right) // 2
    inversions = mergeSortAndCount(arr, left, mid, discordantPairs)
    inversions += mergeSortAndCount(arr, mid + 1, right, discordantPairs)
    inversions += mergeAndCount(arr, left, mid, right, discordantPairs)
    return inversions

def mergeAndCount(arr, left, mid, right, discordantPairs):
    left_arr = arr[left:mid+1]
    right_arr = arr[mid+1:right+1]
    i = j = 0
    k = left
    inversions = 0

    while i < len(left_arr) and j < len(right_arr):
        if left_arr[i] <= right_arr[j]:
            arr[k] = left_arr[i]
            i += 1
        else:
            arr[k] = right_arr[j]
            inversions += (len(left_arr) - i)
            discordantPairs.append((left_arr[i:], right_arr[j]))
            j += 1
        k += 1

    while i < len(left_arr):
        arr[k] = left_arr[i]
        i += 1
        k += 1
    while j < len(right_arr):
        arr[k] = right_arr[j]
        j += 1
        k += 1

    return inversions

def kendallTau(A, B):
    n = len(A)
    rankPairs = [(A[i], B[i]) for i in range(n)]
    rankPairs.sort(key=lambda x: x[0])
    bRanks = [pair[1] for pair in rankPairs]
    discordantPairs = []

    inversions = mergeSortAndCount(bRanks, 0, n - 1, discordantPairs)
    totalPairs = n * (n - 1) / 2
    concordantPairs = totalPairs - inversions
    tau = (concordantPairs - inversions) / totalPairs

    print("\n--- RESULTS ---")
    print(f"Total pairs: {int(totalPairs)}")
    print(f"Concordant pairs: {int(concordantPairs)}")
    print(f"Discordant pairs: {int(inversions)}")
    print(f"Kendall’s Tau: {tau:.3f}")
    print(f"Similarity: {((tau + 1)/2)*100:.2f}%")
    print(f"Dissimilarity: {(1 - ((tau + 1)/2))*100:.2f}%")

    return tau
````

---



### Example Input

```
Enter number of movies: 5
Enter Person A's rankings (space separated): 1 2 3 4 5
Enter Person B's rankings (space separated): 2 1 3 5 4
```

### Example Output

```
--- RESULTS ---
Total pairs: 10
Concordant pairs: 8
Discordant pairs: 2
Kendall’s Tau: 0.6
Similarity: 80.00%
Dissimilarity: 20.00%
```

Conclusion: Rankings are moderately similar.

---

## Results

* Efficient calculation using Merge Sort (O(n log n))
* Works for large ranking lists
* Provides clear and interpretable similarity measures



## Comparison with Existing Work

| Approach                  | Time Complexity | Description                                           |
| ------------------------- | --------------- | ----------------------------------------------------- |
| Naive pairwise comparison | O(n²)           | Compares every possible pair directly                 |
| Merge Sort (This Project) | O(n log n)      | Efficient inversion counting to find discordant pairs |





