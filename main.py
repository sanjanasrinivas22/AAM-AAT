
"""

Movie Ranking Similarity using Kendall's Tau

The program will prompt for:
 - number of movies
 - movie titles (optional; you may press Enter to auto-name them)
 - Person A's rankings (space-separated integers in the order of movie list)
 - Person B's rankings (space-separated integers in the order of movie list)

Output:
 - Total pairs, concordant pairs, discordant pairs
 - Kendall's Tau coefficient
 - Similarity and dissimilarity percentages
 - (For small n) lists of concordant and discordant movie pairs
"""

from typing import List, Tuple


def merge_count_inversions(arr: List[int]) -> Tuple[int, List[Tuple[int, int]]]:
    """
    Count inversions in arr using Merge Sort.
    Returns (inversion_count, list_of_inversion_pairs_as_indices).
    The inversion pair list is generated only for clarity; it can be large O(n^2).
    """
    n = len(arr)
    if n <= 1:
        return 0, []

    temp = [0] * n
    inv_pairs = []

    def _merge_sort(l: int, r: int) -> int:
        if l >= r:
            return 0
        m = (l + r) // 2
        cnt = _merge_sort(l, m)
        cnt += _merge_sort(m + 1, r)

        i, j, k = l, m + 1, l
        while i <= m and j <= r:
            if arr[i] <= arr[j]:
                temp[k] = arr[i]
                i += 1
            else:
                # arr[i] > arr[j] -> inversions with all remaining in left half
                temp[k] = arr[j]
                cnt += (m - i + 1)
                # Save inversion pairs of indices (i..m) with j
                # We record value-pairs for clarity; when arr contains ranks,
                # these are rank-value pairs (not movie indices). If needed,
                # caller can map these back.
                for idx in range(i, m + 1):
                    inv_pairs.append((arr[idx], arr[j]))
                j += 1
            k += 1
        while i <= m:
            temp[k] = arr[i]
            i += 1
            k += 1
        while j <= r:
            temp[k] = arr[j]
            j += 1
            k += 1
        # copy back
        for x in range(l, r + 1):
            arr[x] = temp[x]
        return cnt

    # operate on a copy to avoid mutating caller's list
    arr_copy = arr[:]  # we'll count on this copy inside nested function
    # To let nested function use arr_copy, we rebind arr name locally
    # (closure trick)
    arr = arr_copy
    count = _merge_sort(0, n - 1)
    return count, inv_pairs


def kendall_tau_from_rank_pairs(A_ranks: List[int], B_ranks: List[int]) -> Tuple[float, int, int]:
    """
    Compute Kendall's Tau given two rank lists A_ranks and B_ranks.
    A_ranks and B_ranks must be same-length lists of integers (1..n),
    where the i-th position corresponds to the same movie for both lists.

    The function sorts pairs by A_ranks, then counts inversions in the
    corresponding B_ranks array (this is the standard reduction).
    Returns (tau, concordant_pairs, discordant_pairs)
    """
    n = len(A_ranks)
    if n != len(B_ranks):
        raise ValueError("Rank lists must be of same length")

    if n < 2:
        return 0.0, 0, 0

    # Pair up and sort by A's rank to align with A's order
    rank_pairs = list(zip(A_ranks, B_ranks))
    rank_pairs.sort(key=lambda p: p[0])
    sorted_B = [p[1] for p in rank_pairs]

    # Count inversions in sorted_B; each inversion is a discordant pair
    # Note: merge_count_inversions mutates the list passed to it, so pass a copy
    inversions, _inv_pairs = merge_count_inversions(sorted_B[:])
    total_pairs = n * (n - 1) // 2
    discordant = int(inversions)
    concordant = int(total_pairs - discordant)

    tau = (concordant - discordant) / total_pairs if total_pairs > 0 else 0.0
    return tau, concordant, discordant


def list_concordant_discordant_pairs(movies: List[str], A: List[int], B: List[int]) -> Tuple[List[Tuple[str, str]], List[Tuple[str, str]]]:
    """
    For clarity and small n debugging: explicitly list concordant and discordant pairs of movies.
    Returns (concordant_pairs, discordant_pairs) where each is a list of tuples (movie_i, movie_j)
    with i < j (based on movie list order). Complexity O(n^2) so recommended only for small n.
    """
    n = len(movies)
    concordant = []
    discordant = []
    for i in range(n):
        for j in range(i + 1, n):
            # Compare relative order according to A and B
            a_i, a_j = A[i], A[j]
            b_i, b_j = B[i], B[j]
            if (a_i < a_j and b_i < b_j) or (a_i > a_j and b_i > b_j):
                concordant.append((movies[i], movies[j]))
            else:
                discordant.append((movies[i], movies[j]))
    return concordant, discordant


def prompt_int(prompt_text: str) -> int:
    while True:
        try:
            v = int(input(prompt_text).strip())
            return v
        except ValueError:
            print("Invalid integer. Please try again.")


def prompt_rank_list(n: int, person_label: str, movies: List[str]) -> List[int]:
    """
    Prompt for rank list in the order of movies provided.
    Input format: space-separated n integers (permutation of 1..n).
    """
    while True:
        raw = input(f"Enter {person_label}'s rankings as {n} integers (space-separated) in the order of the movie list:\n").strip()
        parts = raw.split()
        if len(parts) != n:
            print(f"Expected {n} integers, got {len(parts)}. Please try again.")
            continue
        try:
            ranks = [int(x) for x in parts]
        except ValueError:
            print("All entries must be integers. Please try again.")
            continue
        # Validate permutation 1..n and uniqueness
        if sorted(ranks) != list(range(1, n + 1)):
            print(f"Rankings must be a permutation of integers 1 through {n}. Please re-enter.")
            continue
        return ranks


def main():
    print("Movie Ranking Similarity using Kendall's Tau")
    print("===========================================")
    n = prompt_int("Enter number of movies: ")
    if n <= 0:
        print("Number of movies must be positive. Exiting.")
        return

    # Prompt for movie titles (optional)
    print("\nYou may enter movie titles one per line, or press Enter to use default names.")
    movies = []
    for i in range(n):
        title = input(f"Title for movie {i + 1} (press Enter to auto-name): ").strip()
        if not title:
            title = f"Movie_{i + 1}"
        movies.append(title)

    print("\nMovies (in the order below) will be used to enter rankings:")
    for idx, title in enumerate(movies, start=1):
        print(f"{idx}. {title}")

    # Prompt for Person A and Person B rankings
    A_ranks = prompt_rank_list(n, "Person A", movies)
    B_ranks = prompt_rank_list(n, "Person B", movies)

    # Display paired ranks in movies order
    print("\nRankings per movie (movie : A_rank , B_rank):")
    for title, a, b in zip(movies, A_ranks, B_ranks):
        print(f"{title} : {a} , {b}")

    # Compute Kendall's Tau
    tau, concordant, discordant = kendall_tau_from_rank_pairs(A_ranks, B_ranks)
    total_pairs = n * (n - 1) // 2

    print("\n--- RESULTS ---")
    print(f"Total pairs: {total_pairs}")
    print(f"Concordant pairs: {concordant}")
    print(f"Discordant pairs: {discordant}")
    print(f"Kendall's Tau: {tau:.6f}")
    similarity_pct = ((tau + 1.0) / 2.0) * 100.0
    dissimilarity_pct = 100.0 - similarity_pct
    print(f"Similarity: {similarity_pct:.2f}%")
    print(f"Dissimilarity: {dissimilarity_pct:.2f}%")
    if tau == 1.0:
        print("Conclusion: Rankings are identical (perfect agreement).")
    elif tau == -1.0:
        print("Conclusion: Rankings are perfectly reversed (perfect disagreement).")
    else:
        print("Conclusion: Partial agreement as indicated by Kendall's Tau.")

    # For small n, optionally list concordant/discordant pairs for clarity
    if n <= 12:
        show_pairs = input("\nWould you like to list concordant and discordant movie pairs? (y/N): ").strip().lower()
        if show_pairs == 'y':
            concordant_pairs, discordant_pairs = list_concordant_discordant_pairs(movies, A_ranks, B_ranks)
            print(f"\nConcordant pairs ({len(concordant_pairs)}):")
            for p in concordant_pairs:
                print(f"  {p[0]}  <>  {p[1]}")
            print(f"\nDiscordant pairs ({len(discordant_pairs)}):")
            for p in discordant_pairs:
                print(f"  {p[0]}  <>  {p[1]}")

    print("\nProgram finished.")


if __name__ == "__main__":
    main()
