# LeetCode Solutions

Own solutions to LeetCode problems: the Top Interview 150 study plan, plus a second batch of 150 well-known interview problems (NeetCode / Blind 75 / popular Medium-Hard classics). Each file has a short summary in my own words, the approach, complexity, a LeetCode-style `Solution` (or design) class, and a self-test with the official examples:

```bash
python3 python/solutions/0001_two_sum.py  # prints OK
```

Progress: **300 solutions done and verified** (150 Top Interview 150 + 150 additional).

## Languages

- **Python** — 300 solutions in [`python/solutions/`](python/solutions/).
- C++, Java, and other languages can be added later in parallel folders (`cpp/`, `java/`, …) with the same file naming.



## Array/String

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 88 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | Easy | merge from back | [0088_merge_sorted_array.py](python/solutions/0088_merge_sorted_array.py) |
| 27 | [Remove Element](https://leetcode.com/problems/remove-element/) | Easy | write pointer filter | [0027_remove_element.py](python/solutions/0027_remove_element.py) |
| 26 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Easy | write pointer dedupe | [0026_remove_duplicates_from_sorted_array.py](python/solutions/0026_remove_duplicates_from_sorted_array.py) |
| 80 | [Remove Duplicates from Sorted Array II](https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/) | Medium | allow at most two | [0080_remove_duplicates_from_sorted_array_ii.py](python/solutions/0080_remove_duplicates_from_sorted_array_ii.py) |
| 169 | [Majority Element](https://leetcode.com/problems/majority-element/) | Easy | Boyer-Moore voting | [0169_majority_element.py](python/solutions/0169_majority_element.py) |
| 189 | [Rotate Array](https://leetcode.com/problems/rotate-array/) | Medium | triple reversal | [0189_rotate_array.py](python/solutions/0189_rotate_array.py) |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | track min price | [0121_best_time_to_buy_and_sell_stock.py](python/solutions/0121_best_time_to_buy_and_sell_stock.py) |
| 122 | [Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/) | Medium | sum positive rises | [0122_best_time_to_buy_and_sell_stock_ii.py](python/solutions/0122_best_time_to_buy_and_sell_stock_ii.py) |
| 55 | [Jump Game](https://leetcode.com/problems/jump-game/) | Medium | greedy farthest reach | [0055_jump_game.py](python/solutions/0055_jump_game.py) |
| 45 | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) | Medium | BFS layer greedy | [0045_jump_game_ii.py](python/solutions/0045_jump_game_ii.py) |
| 274 | [H-Index](https://leetcode.com/problems/h-index/) | Medium | sort descending scan | [0274_h_index.py](python/solutions/0274_h_index.py) |
| 380 | [Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/) | Medium | list plus index dict | [0380_insert_delete_getrandom_o1.py](python/solutions/0380_insert_delete_getrandom_o1.py) |
| 238 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | prefix and suffix products | [0238_product_of_array_except_self.py](python/solutions/0238_product_of_array_except_self.py) |
| 134 | [Gas Station](https://leetcode.com/problems/gas-station/) | Medium | reset start on negative tank | [0134_gas_station.py](python/solutions/0134_gas_station.py) |
| 135 | [Candy](https://leetcode.com/problems/candy/) | Hard | two directional passes | [0135_candy.py](python/solutions/0135_candy.py) |
| 42 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Hard | two pointers running maxima | [0042_trapping_rain_water.py](python/solutions/0042_trapping_rain_water.py) |
| 13 | [Roman to Integer](https://leetcode.com/problems/roman-to-integer/) | Easy | subtract before larger | [0013_roman_to_integer.py](python/solutions/0013_roman_to_integer.py) |
| 12 | [Integer to Roman](https://leetcode.com/problems/integer-to-roman/) | Medium | greedy symbol table | [0012_integer_to_roman.py](python/solutions/0012_integer_to_roman.py) |
| 58 | [Length of Last Word](https://leetcode.com/problems/length-of-last-word/) | Easy | scan from end | [0058_length_of_last_word.py](python/solutions/0058_length_of_last_word.py) |
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Easy | shrink candidate prefix | [0014_longest_common_prefix.py](python/solutions/0014_longest_common_prefix.py) |
| 151 | [Reverse Words in a String](https://leetcode.com/problems/reverse-words-in-a-string/) | Medium | split reverse join | [0151_reverse_words_in_a_string.py](python/solutions/0151_reverse_words_in_a_string.py) |
| 6 | [Zigzag Conversion](https://leetcode.com/problems/zigzag-conversion/) | Medium | bouncing row cursor | [0006_zigzag_conversion.py](python/solutions/0006_zigzag_conversion.py) |
| 28 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy | KMP pattern matching | [0028_find_the_index_of_the_first_occurrence_in_a_string.py](python/solutions/0028_find_the_index_of_the_first_occurrence_in_a_string.py) |
| 68 | [Text Justification](https://leetcode.com/problems/text-justification/) | Hard | greedy lines spread spaces | [0068_text_justification.py](python/solutions/0068_text_justification.py) |

## Two Pointers

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | skip non-alphanumeric | [0125_valid_palindrome.py](python/solutions/0125_valid_palindrome.py) |
| 392 | [Is Subsequence](https://leetcode.com/problems/is-subsequence/) | Easy | single scan match | [0392_is_subsequence.py](python/solutions/0392_is_subsequence.py) |
| 167 | [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Medium | converging pointers | [0167_two_sum_ii_input_array_is_sorted.py](python/solutions/0167_two_sum_ii_input_array_is_sorted.py) |
| 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | move shorter wall | [0011_container_with_most_water.py](python/solutions/0011_container_with_most_water.py) |
| 15 | [3Sum](https://leetcode.com/problems/3sum/) | Medium | sort fix sweep dedupe | [0015_3sum.py](python/solutions/0015_3sum.py) |

## Sliding Window

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 209 | [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Medium | grow shrink window | [0209_minimum_size_subarray_sum.py](python/solutions/0209_minimum_size_subarray_sum.py) |
| 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | last-seen index window | [0003_longest_substring_without_repeating_characters.py](python/solutions/0003_longest_substring_without_repeating_characters.py) |
| 30 | [Substring with Concatenation of All Words](https://leetcode.com/problems/substring-with-concatenation-of-all-words/) | Hard | offset chunk-count window | [0030_substring_with_concatenation_of_all_words.py](python/solutions/0030_substring_with_concatenation_of_all_words.py) |
| 76 | [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | Hard | expand then shrink window | [0076_minimum_window_substring.py](python/solutions/0076_minimum_window_substring.py) |

## Matrix

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 36 | [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | Medium | row/col/box seen sets | [0036_valid_sudoku.py](python/solutions/0036_valid_sudoku.py) |
| 54 | [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | Medium | shrinking boundaries | [0054_spiral_matrix.py](python/solutions/0054_spiral_matrix.py) |
| 48 | [Rotate Image](https://leetcode.com/problems/rotate-image/) | Medium | transpose then reverse rows | [0048_rotate_image.py](python/solutions/0048_rotate_image.py) |
| 73 | [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) | Medium | first row/col markers | [0073_set_matrix_zeroes.py](python/solutions/0073_set_matrix_zeroes.py) |
| 289 | [Game of Life](https://leetcode.com/problems/game-of-life/) | Medium | in-place state encoding | [0289_game_of_life.py](python/solutions/0289_game_of_life.py) |

## Hashmap

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 383 | [Ransom Note](https://leetcode.com/problems/ransom-note/) | Easy | letter counter | [0383_ransom_note.py](python/solutions/0383_ransom_note.py) |
| 205 | [Isomorphic Strings](https://leetcode.com/problems/isomorphic-strings/) | Easy | two-way mapping | [0205_isomorphic_strings.py](python/solutions/0205_isomorphic_strings.py) |
| 290 | [Word Pattern](https://leetcode.com/problems/word-pattern/) | Easy | two-way mapping | [0290_word_pattern.py](python/solutions/0290_word_pattern.py) |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | character counter | [0242_valid_anagram.py](python/solutions/0242_valid_anagram.py) |
| 49 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | sorted-letter key buckets | [0049_group_anagrams.py](python/solutions/0049_group_anagrams.py) |
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | complement lookup | [0001_two_sum.py](python/solutions/0001_two_sum.py) |
| 202 | [Happy Number](https://leetcode.com/problems/happy-number/) | Easy | visited set cycle check | [0202_happy_number.py](python/solutions/0202_happy_number.py) |
| 219 | [Contains Duplicate II](https://leetcode.com/problems/contains-duplicate-ii/) | Easy | last index map | [0219_contains_duplicate_ii.py](python/solutions/0219_contains_duplicate_ii.py) |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | set, count from starts | [0128_longest_consecutive_sequence.py](python/solutions/0128_longest_consecutive_sequence.py) |

## Intervals

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 228 | [Summary Ranges](https://leetcode.com/problems/summary-ranges/) | Easy | single scan runs | [0228_summary_ranges.py](python/solutions/0228_summary_ranges.py) |
| 56 | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Medium | sort and sweep merge | [0056_merge_intervals.py](python/solutions/0056_merge_intervals.py) |
| 57 | [Insert Interval](https://leetcode.com/problems/insert-interval/) | Medium | absorb overlapping intervals | [0057_insert_interval.py](python/solutions/0057_insert_interval.py) |
| 452 | [Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | Medium | greedy by earliest end | [0452_minimum_number_of_arrows_to_burst_balloons.py](python/solutions/0452_minimum_number_of_arrows_to_burst_balloons.py) |

## Stack

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | opener stack matching | [0020_valid_parentheses.py](python/solutions/0020_valid_parentheses.py) |
| 71 | [Simplify Path](https://leetcode.com/problems/simplify-path/) | Medium | component stack | [0071_simplify_path.py](python/solutions/0071_simplify_path.py) |
| 155 | [Min Stack](https://leetcode.com/problems/min-stack/) | Medium | value/min pairs | [0155_min_stack.py](python/solutions/0155_min_stack.py) |
| 150 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Medium | operand stack | [0150_evaluate_reverse_polish_notation.py](python/solutions/0150_evaluate_reverse_polish_notation.py) |
| 224 | [Basic Calculator](https://leetcode.com/problems/basic-calculator/) | Hard | sign stack for parentheses | [0224_basic_calculator.py](python/solutions/0224_basic_calculator.py) |

## Linked List

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 141 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | Easy | Floyd tortoise and hare | [0141_linked_list_cycle.py](python/solutions/0141_linked_list_cycle.py) |
| 2 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | Medium | carry walk, dummy head | [0002_add_two_numbers.py](python/solutions/0002_add_two_numbers.py) |
| 21 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Easy | dummy head relinking | [0021_merge_two_sorted_lists.py](python/solutions/0021_merge_two_sorted_lists.py) |
| 138 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Medium | interleaved copies | [0138_copy_list_with_random_pointer.py](python/solutions/0138_copy_list_with_random_pointer.py) |
| 92 | [Reverse Linked List II](https://leetcode.com/problems/reverse-linked-list-ii/) | Medium | In-place reversal of sublist with dummy head | [0092_reverse_linked_list_ii.py](python/solutions/0092_reverse_linked_list_ii.py) |
| 25 | [Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | Hard | Check k nodes exist, reverse each block iteratively | [0025_reverse_nodes_in_k_group.py](python/solutions/0025_reverse_nodes_in_k_group.py) |
| 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | Two pointers with a gap of n behind a dummy head | [0019_remove_nth_node_from_end_of_list.py](python/solutions/0019_remove_nth_node_from_end_of_list.py) |
| 82 | [Remove Duplicates from Sorted List II](https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/) | Medium | Skip whole runs of equal values behind a dummy head | [0082_remove_duplicates_from_sorted_list_ii.py](python/solutions/0082_remove_duplicates_from_sorted_list_ii.py) |
| 61 | [Rotate List](https://leetcode.com/problems/rotate-list/) | Medium | Close the list into a ring and cut at the new tail | [0061_rotate_list.py](python/solutions/0061_rotate_list.py) |
| 86 | [Partition List](https://leetcode.com/problems/partition-list/) | Medium | Stable split into two chains, then concatenate | [0086_partition_list.py](python/solutions/0086_partition_list.py) |
| 146 | [LRU Cache](https://leetcode.com/problems/lru-cache/) | Medium | Hash map plus doubly linked list ordered by recency | [0146_lru_cache.py](python/solutions/0146_lru_cache.py) |

## Binary Tree General

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | Recursive height: 1 + max of subtree depths | [0104_maximum_depth_of_binary_tree.py](python/solutions/0104_maximum_depth_of_binary_tree.py) |
| 100 | [Same Tree](https://leetcode.com/problems/same-tree/) | Easy | Simultaneous recursion comparing structure and values | [0100_same_tree.py](python/solutions/0100_same_tree.py) |
| 226 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | Easy | Swap children recursively at every node | [0226_invert_binary_tree.py](python/solutions/0226_invert_binary_tree.py) |
| 101 | [Symmetric Tree](https://leetcode.com/problems/symmetric-tree/) | Easy | Mirror-check the two subtrees against each other | [0101_symmetric_tree.py](python/solutions/0101_symmetric_tree.py) |
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Medium | Preorder root + inorder index map to split ranges | [0105_construct_binary_tree_from_preorder_and_inorder_traversal.py](python/solutions/0105_construct_binary_tree_from_preorder_and_inorder_traversal.py) |
| 106 | [Construct Binary Tree from Inorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/) | Medium | Postorder root from the end + inorder index map | [0106_construct_binary_tree_from_inorder_and_postorder_traversal.py](python/solutions/0106_construct_binary_tree_from_inorder_and_postorder_traversal.py) |
| 117 | [Populating Next Right Pointers in Each Node II](https://leetcode.com/problems/populating-next-right-pointers-in-each-node-ii/) | Medium | Level walk using next pointers, dummy head for next level | [0117_populating_next_right_pointers_in_each_node_ii.py](python/solutions/0117_populating_next_right_pointers_in_each_node_ii.py) |
| 114 | [Flatten Binary Tree to Linked List](https://leetcode.com/problems/flatten-binary-tree-to-linked-list/) | Medium | Reverse preorder rewiring via a prev pointer | [0114_flatten_binary_tree_to_linked_list.py](python/solutions/0114_flatten_binary_tree_to_linked_list.py) |
| 112 | [Path Sum](https://leetcode.com/problems/path-sum/) | Easy | Subtract values down root-to-leaf paths | [0112_path_sum.py](python/solutions/0112_path_sum.py) |
| 129 | [Sum Root to Leaf Numbers](https://leetcode.com/problems/sum-root-to-leaf-numbers/) | Medium | DFS carrying the number built so far | [0129_sum_root_to_leaf_numbers.py](python/solutions/0129_sum_root_to_leaf_numbers.py) |
| 124 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard | Post-order gains, clamping negative branches to zero | [0124_binary_tree_maximum_path_sum.py](python/solutions/0124_binary_tree_maximum_path_sum.py) |
| 173 | [Binary Search Tree Iterator](https://leetcode.com/problems/binary-search-tree-iterator/) | Medium | Lazy inorder walk with an explicit stack | [0173_binary_search_tree_iterator.py](python/solutions/0173_binary_search_tree_iterator.py) |
| 222 | [Count Complete Tree Nodes](https://leetcode.com/problems/count-complete-tree-nodes/) | Easy | Compare left/right spine heights to spot perfect subtrees | [0222_count_complete_tree_nodes.py](python/solutions/0222_count_complete_tree_nodes.py) |
| 236 | [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Medium | Post-order search returning found targets upward | [0236_lowest_common_ancestor_of_a_binary_tree.py](python/solutions/0236_lowest_common_ancestor_of_a_binary_tree.py) |

## Binary Tree BFS

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 199 | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | Medium | Level-order BFS keeping the last value per level | [0199_binary_tree_right_side_view.py](python/solutions/0199_binary_tree_right_side_view.py) |
| 637 | [Average of Levels in Binary Tree](https://leetcode.com/problems/average-of-levels-in-binary-tree/) | Easy | Level-order BFS averaging each level | [0637_average_of_levels_in_binary_tree.py](python/solutions/0637_average_of_levels_in_binary_tree.py) |
| 102 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Medium | Queue-based BFS grouped by level | [0102_binary_tree_level_order_traversal.py](python/solutions/0102_binary_tree_level_order_traversal.py) |
| 103 | [Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/) | Medium | Level-order BFS reversing alternate levels | [0103_binary_tree_zigzag_level_order_traversal.py](python/solutions/0103_binary_tree_zigzag_level_order_traversal.py) |

## Binary Search Tree

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 530 | [Minimum Absolute Difference in BST](https://leetcode.com/problems/minimum-absolute-difference-in-bst/) | Easy | Inorder scan comparing neighbouring values | [0530_minimum_absolute_difference_in_bst.py](python/solutions/0530_minimum_absolute_difference_in_bst.py) |
| 230 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | Medium | Iterative inorder walk stopping at the kth node | [0230_kth_smallest_element_in_a_bst.py](python/solutions/0230_kth_smallest_element_in_a_bst.py) |
| 98 | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) | Medium | Recursion carrying an allowed value interval | [0098_validate_binary_search_tree.py](python/solutions/0098_validate_binary_search_tree.py) |

## Graph General

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | Flood-fill each land component once (DFS) | [0200_number_of_islands.py](python/solutions/0200_number_of_islands.py) |
| 130 | [Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) | Medium | Mark border-connected O cells safe, flip the rest | [0130_surrounded_regions.py](python/solutions/0130_surrounded_regions.py) |
| 133 | [Clone Graph](https://leetcode.com/problems/clone-graph/) | Medium | DFS with memo map of clones | [0133_clone_graph.py](python/solutions/0133_clone_graph.py) |
| 399 | [Evaluate Division](https://leetcode.com/problems/evaluate-division/) | Medium | Weighted graph DFS per query | [0399_evaluate_division.py](python/solutions/0399_evaluate_division.py) |
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | Kahn topological sort cycle check | [0207_course_schedule.py](python/solutions/0207_course_schedule.py) |
| 210 | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Medium | Kahn topological sort recording order | [0210_course_schedule_ii.py](python/solutions/0210_course_schedule_ii.py) |

## Graph BFS

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 909 | [Snakes and Ladders](https://leetcode.com/problems/snakes-and-ladders/) | Medium | Flatten board and BFS on squares | [0909_snakes_and_ladders.py](python/solutions/0909_snakes_and_ladders.py) |
| 433 | [Minimum Genetic Mutation](https://leetcode.com/problems/minimum-genetic-mutation/) | Medium | BFS over bank genes differing by one | [0433_minimum_genetic_mutation.py](python/solutions/0433_minimum_genetic_mutation.py) |
| 127 | [Word Ladder](https://leetcode.com/problems/word-ladder/) | Hard | BFS generating one-letter neighbours | [0127_word_ladder.py](python/solutions/0127_word_ladder.py) |

## Trie

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 208 | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | Medium | Dict-children trie nodes | [0208_implement_trie_prefix_tree.py](python/solutions/0208_implement_trie_prefix_tree.py) |
| 211 | [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | Medium | Trie DFS branching on dot wildcard | [0211_design_add_and_search_words_data_structure.py](python/solutions/0211_design_add_and_search_words_data_structure.py) |
| 212 | [Word Search II](https://leetcode.com/problems/word-search-ii/) | Hard | Trie-guided board DFS with pruning | [0212_word_search_ii.py](python/solutions/0212_word_search_ii.py) |

## Backtracking

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 17 | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | Medium | Backtrack over keypad letters | [0017_letter_combinations_of_a_phone_number.py](python/solutions/0017_letter_combinations_of_a_phone_number.py) |
| 77 | [Combinations](https://leetcode.com/problems/combinations/) | Medium | Backtrack with remaining-count pruning | [0077_combinations.py](python/solutions/0077_combinations.py) |
| 46 | [Permutations](https://leetcode.com/problems/permutations/) | Medium | Backtrack with used flags | [0046_permutations.py](python/solutions/0046_permutations.py) |
| 39 | [Combination Sum](https://leetcode.com/problems/combination-sum/) | Medium | Sorted backtrack with reuse and pruning | [0039_combination_sum.py](python/solutions/0039_combination_sum.py) |
| 52 | [N-Queens II](https://leetcode.com/problems/n-queens-ii/) | Hard | Row backtrack with column/diagonal sets | [0052_n_queens_ii.py](python/solutions/0052_n_queens_ii.py) |
| 22 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Medium | Backtrack keeping opens >= closes | [0022_generate_parentheses.py](python/solutions/0022_generate_parentheses.py) |
| 79 | [Word Search](https://leetcode.com/problems/word-search/) | Medium | Board DFS marking visited in place | [0079_word_search.py](python/solutions/0079_word_search.py) |

## Divide & Conquer

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 108 | [Convert Sorted Array to Binary Search Tree](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/) | Easy | Middle element as root recurse halves | [0108_convert_sorted_array_to_binary_search_tree.py](python/solutions/0108_convert_sorted_array_to_binary_search_tree.py) |
| 148 | [Sort List](https://leetcode.com/problems/sort-list/) | Medium | Linked-list merge sort | [0148_sort_list.py](python/solutions/0148_sort_list.py) |
| 427 | [Construct Quad Tree](https://leetcode.com/problems/construct-quad-tree/) | Medium | Recurse quadrants until uniform | [0427_construct_quad_tree.py](python/solutions/0427_construct_quad_tree.py) |
| 23 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | Pairwise divide-and-conquer merging | [0023_merge_k_sorted_lists.py](python/solutions/0023_merge_k_sorted_lists.py) |

## Kadane's Algorithm

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Medium | Kadane running maximum | [0053_maximum_subarray.py](python/solutions/0053_maximum_subarray.py) |
| 918 | [Maximum Sum Circular Subarray](https://leetcode.com/problems/maximum-sum-circular-subarray/) | Medium | Max of Kadane max and total minus Kadane min | [0918_maximum_sum_circular_subarray.py](python/solutions/0918_maximum_sum_circular_subarray.py) |

## Binary Search

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 35 | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) | Easy | Lower-bound binary search | [0035_search_insert_position.py](python/solutions/0035_search_insert_position.py) |
| 74 | [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | Medium | Binary search flattened matrix index | [0074_search_a_2d_matrix.py](python/solutions/0074_search_a_2d_matrix.py) |
| 162 | [Find Peak Element](https://leetcode.com/problems/find-peak-element/) | Medium | Binary search uphill | [0162_find_peak_element.py](python/solutions/0162_find_peak_element.py) |
| 33 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Medium | Identify sorted half each step | [0033_search_in_rotated_sorted_array.py](python/solutions/0033_search_in_rotated_sorted_array.py) |
| 34 | [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | Medium | Two lower-bound searches | [0034_find_first_and_last_position_of_element_in_sorted_array.py](python/solutions/0034_find_first_and_last_position_of_element_in_sorted_array.py) |
| 153 | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | Medium | Compare mid with right end | [0153_find_minimum_in_rotated_sorted_array.py](python/solutions/0153_find_minimum_in_rotated_sorted_array.py) |
| 4 | [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | Hard | Binary search partition of shorter array | [0004_median_of_two_sorted_arrays.py](python/solutions/0004_median_of_two_sorted_arrays.py) |

## Heap

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 215 | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Medium | Min-heap of size k | [0215_kth_largest_element_in_an_array.py](python/solutions/0215_kth_largest_element_in_an_array.py) |
| 502 | [IPO](https://leetcode.com/problems/ipo/) | Hard | Sort by capital and max-heap of affordable profits | [0502_ipo.py](python/solutions/0502_ipo.py) |
| 373 | [Find K Pairs with Smallest Sums](https://leetcode.com/problems/find-k-pairs-with-smallest-sums/) | Medium | Heap over pairs expanding second index | [0373_find_k_pairs_with_smallest_sums.py](python/solutions/0373_find_k_pairs_with_smallest_sums.py) |
| 295 | [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | Hard | Two heaps balancing lower and upper halves | [0295_find_median_from_data_stream.py](python/solutions/0295_find_median_from_data_stream.py) |

## Bit Manipulation

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 67 | [Add Binary](https://leetcode.com/problems/add-binary/) | Easy | Right-to-left addition with carry | [0067_add_binary.py](python/solutions/0067_add_binary.py) |
| 190 | [Reverse Bits](https://leetcode.com/problems/reverse-bits/) | Easy | Build reversed value bit by bit | [0190_reverse_bits.py](python/solutions/0190_reverse_bits.py) |
| 191 | [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) | Easy | Clear lowest set bit repeatedly | [0191_number_of_1_bits.py](python/solutions/0191_number_of_1_bits.py) |
| 136 | [Single Number](https://leetcode.com/problems/single-number/) | Easy | XOR cancellation | [0136_single_number.py](python/solutions/0136_single_number.py) |
| 137 | [Single Number II](https://leetcode.com/problems/single-number-ii/) | Medium | Ones and twos bitwise counters modulo three | [0137_single_number_ii.py](python/solutions/0137_single_number_ii.py) |
| 201 | [Bitwise AND of Numbers Range](https://leetcode.com/problems/bitwise-and-of-numbers-range/) | Medium | Common binary prefix of endpoints | [0201_bitwise_and_of_numbers_range.py](python/solutions/0201_bitwise_and_of_numbers_range.py) |

## Math

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 9 | [Palindrome Number](https://leetcode.com/problems/palindrome-number/) | Easy | Reverse half the digits | [0009_palindrome_number.py](python/solutions/0009_palindrome_number.py) |
| 66 | [Plus One](https://leetcode.com/problems/plus-one/) | Easy | Propagate carry from least significant digit | [0066_plus_one.py](python/solutions/0066_plus_one.py) |
| 172 | [Factorial Trailing Zeroes](https://leetcode.com/problems/factorial-trailing-zeroes/) | Medium | Count factors of five | [0172_factorial_trailing_zeroes.py](python/solutions/0172_factorial_trailing_zeroes.py) |
| 69 | [Sqrt(x)](https://leetcode.com/problems/sqrtx/) | Easy | Binary search on answer | [0069_sqrtx.py](python/solutions/0069_sqrtx.py) |
| 50 | [Pow(x, n)](https://leetcode.com/problems/powx-n/) | Medium | Binary exponentiation | [0050_powx_n.py](python/solutions/0050_powx_n.py) |
| 149 | [Max Points on a Line](https://leetcode.com/problems/max-points-on-a-line/) | Hard | Normalised slopes from each point | [0149_max_points_on_a_line.py](python/solutions/0149_max_points_on_a_line.py) |

## 1D DP

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 70 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy | Fibonacci recurrence with two variables | [0070_climbing_stairs.py](python/solutions/0070_climbing_stairs.py) |
| 198 | [House Robber](https://leetcode.com/problems/house-robber/) | Medium | Take or skip each house | [0198_house_robber.py](python/solutions/0198_house_robber.py) |
| 139 | [Word Break](https://leetcode.com/problems/word-break/) | Medium | Prefix reachability DP over dictionary words | [0139_word_break.py](python/solutions/0139_word_break.py) |
| 322 | [Coin Change](https://leetcode.com/problems/coin-change/) | Medium | Unbounded knapsack DP for fewest coins | [0322_coin_change.py](python/solutions/0322_coin_change.py) |
| 300 | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | Medium | Patience piles with binary search | [0300_longest_increasing_subsequence.py](python/solutions/0300_longest_increasing_subsequence.py) |

## Multidimensional DP

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 120 | [Triangle](https://leetcode.com/problems/triangle/) | Medium | Bottom-up DP collapsing rows | [0120_triangle.py](python/solutions/0120_triangle.py) |
| 64 | [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | Medium | Grid DP with rolling row | [0064_minimum_path_sum.py](python/solutions/0064_minimum_path_sum.py) |
| 63 | [Unique Paths II](https://leetcode.com/problems/unique-paths-ii/) | Medium | Grid DP counting paths around obstacles | [0063_unique_paths_ii.py](python/solutions/0063_unique_paths_ii.py) |
| 5 | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | Medium | Expand around each centre | [0005_longest_palindromic_substring.py](python/solutions/0005_longest_palindromic_substring.py) |
| 97 | [Interleaving String](https://leetcode.com/problems/interleaving-string/) | Medium | Rolling-row DP over prefixes of both strings | [0097_interleaving_string.py](python/solutions/0097_interleaving_string.py) |
| 72 | [Edit Distance](https://leetcode.com/problems/edit-distance/) | Medium | Levenshtein DP with rolling row | [0072_edit_distance.py](python/solutions/0072_edit_distance.py) |
| 123 | [Best Time to Buy and Sell Stock III](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/) | Hard | State machine for two transactions | [0123_best_time_to_buy_and_sell_stock_iii.py](python/solutions/0123_best_time_to_buy_and_sell_stock_iii.py) |
| 188 | [Best Time to Buy and Sell Stock IV](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/) | Hard | State machine for k transactions with greedy shortcut | [0188_best_time_to_buy_and_sell_stock_iv.py](python/solutions/0188_best_time_to_buy_and_sell_stock_iv.py) |
| 221 | [Maximal Square](https://leetcode.com/problems/maximal-square/) | Medium | DP side length of square ending at each cell | [0221_maximal_square.py](python/solutions/0221_maximal_square.py) |

## Additional 150 (beyond Top Interview 150)

| # | Problem | Difficulty | Approach | Solution |
|---|---|---|---|---|
| 7 | [Reverse Integer](https://leetcode.com/problems/reverse-integer/) | Medium | pop digits off the absolute value and build the result, checking the 32-bit bound | [0007_reverse_integer.py](python/solutions/0007_reverse_integer.py) |
| 8 | [String to Integer (atoi)](https://leetcode.com/problems/string-to-integer-atoi/) | Medium | skip spaces, read an optional sign, then accumulate digits until a non-digit | [0008_string_to_integer_atoi.py](python/solutions/0008_string_to_integer_atoi.py) |
| 10 | [Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | Hard | DP over prefixes; '*' either skips its element or consumes one matching character | [0010_regular_expression_matching.py](python/solutions/0010_regular_expression_matching.py) |
| 16 | [3Sum Closest](https://leetcode.com/problems/3sum-closest/) | Medium | sort, fix one element, then two-pointer scan tracking the best sum seen | [0016_3sum_closest.py](python/solutions/0016_3sum_closest.py) |
| 18 | [4Sum](https://leetcode.com/problems/4sum/) | Medium | sort, fix two elements with duplicate skipping, then two-pointer scan for the rest | [0018_4sum.py](python/solutions/0018_4sum.py) |
| 29 | [Divide Two Integers](https://leetcode.com/problems/divide-two-integers/) | Medium | repeatedly subtract doubled copies of the divisor, accumulating the quotient in chunks | [0029_divide_two_integers.py](python/solutions/0029_divide_two_integers.py) |
| 31 | [Next Permutation](https://leetcode.com/problems/next-permutation/) | Medium | find the rightmost ascent, swap with the smallest larger element to its right, reverse ... | [0031_next_permutation.py](python/solutions/0031_next_permutation.py) |
| 32 | [Longest Valid Parentheses](https://leetcode.com/problems/longest-valid-parentheses/) | Hard | stack of indices seeded with -1; each ')' pops and measures back to the new top | [0032_longest_valid_parentheses.py](python/solutions/0032_longest_valid_parentheses.py) |
| 38 | [Count And Say](https://leetcode.com/problems/count-and-say/) | Medium | start from "1" and rebuild each term by run-length encoding the previous one | [0038_count_and_say.py](python/solutions/0038_count_and_say.py) |
| 41 | [First Missing Positive](https://leetcode.com/problems/first-missing-positive/) | Hard | cyclically swap each value v in [1, n] into slot v-1, then scan for the first mismatch | [0041_first_missing_positive.py](python/solutions/0041_first_missing_positive.py) |
| 43 | [Multiply Strings](https://leetcode.com/problems/multiply-strings/) | Medium | grade-school multiplication into a digit array, then propagate carries | [0043_multiply_strings.py](python/solutions/0043_multiply_strings.py) |
| 44 | [Wildcard Matching](https://leetcode.com/problems/wildcard-matching/) | Hard | greedy scan; on mismatch after a '*', backtrack so the star consumes one more character | [0044_wildcard_matching.py](python/solutions/0044_wildcard_matching.py) |
| 47 | [Permutations II](https://leetcode.com/problems/permutations-ii/) | Medium | backtrack over a frequency counter so equal values are never branched on twice | [0047_permutations_ii.py](python/solutions/0047_permutations_ii.py) |
| 51 | [N-Queens](https://leetcode.com/problems/n-queens/) | Hard | row-by-row backtracking with sets for columns and both diagonals | [0051_n_queens.py](python/solutions/0051_n_queens.py) |
| 59 | [Spiral Matrix II](https://leetcode.com/problems/spiral-matrix-ii/) | Medium | walk with a direction vector, turning right whenever the next cell is blocked | [0059_spiral_matrix_ii.py](python/solutions/0059_spiral_matrix_ii.py) |
| 60 | [Permutation Sequence](https://leetcode.com/problems/permutation-sequence/) | Hard | factorial number system; each digit choice skips whole blocks of (remaining-1)! permuta... | [0060_permutation_sequence.py](python/solutions/0060_permutation_sequence.py) |
| 75 | [Sort Colors](https://leetcode.com/problems/sort-colors/) | Medium | Dutch national flag with three pointers bounding the 0, unknown, and 2 regions | [0075_sort_colors.py](python/solutions/0075_sort_colors.py) |
| 78 | [Subsets](https://leetcode.com/problems/subsets/) | Medium | backtrack, recording the current path at each node before extending it | [0078_subsets.py](python/solutions/0078_subsets.py) |
| 81 | [Search in Rotated Sorted Array II](https://leetcode.com/problems/search-in-rotated-sorted-array-ii/) | Medium | binary search; when ends and middle are equal, shrink both ends, else discard the unsor... | [0081_search_in_rotated_sorted_array_ii.py](python/solutions/0081_search_in_rotated_sorted_array_ii.py) |
| 84 | [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Hard | monotonic increasing stack; a shorter bar pops taller ones and fixes their maximal width | [0084_largest_rectangle_in_histogram.py](python/solutions/0084_largest_rectangle_in_histogram.py) |
| 85 | [Maximal Rectangle](https://leetcode.com/problems/maximal-rectangle/) | Hard | accumulate column heights row by row and solve each row as a histogram with a monotonic... | [0085_maximal_rectangle.py](python/solutions/0085_maximal_rectangle.py) |
| 90 | [Subsets II](https://leetcode.com/problems/subsets-ii/) | Medium | sort, then backtrack while skipping a duplicate value at the same recursion level | [0090_subsets_ii.py](python/solutions/0090_subsets_ii.py) |
| 93 | [Restore IP Addresses](https://leetcode.com/problems/restore-ip-addresses/) | Medium | backtrack over four segments of length 1-3, rejecting leading zeros and values over 255 | [0093_restore_ip_addresses.py](python/solutions/0093_restore_ip_addresses.py) |
| 95 | [Unique Binary Search Trees II](https://leetcode.com/problems/unique-binary-search-trees-ii/) | Medium | for each choice of root, combine every left subtree with every right subtree recursively | [0095_unique_binary_search_trees_ii.py](python/solutions/0095_unique_binary_search_trees_ii.py) |
| 96 | [Unique Binary Search Trees](https://leetcode.com/problems/unique-binary-search-trees/) | Medium | Catalan DP; each root choice multiplies the counts of its left and right subtrees | [0096_unique_binary_search_trees.py](python/solutions/0096_unique_binary_search_trees.py) |
| 99 | [Recover Binary Search Tree](https://leetcode.com/problems/recover-binary-search-tree/) | Medium | inorder scan finds the two out-of-order values; swap them back | [0099_recover_binary_search_tree.py](python/solutions/0099_recover_binary_search_tree.py) |
| 107 | [Binary Tree Level Order Traversal II](https://leetcode.com/problems/binary-tree-level-order-traversal-ii/) | Medium | queue BFS collecting levels top-down, then reverse the list of levels | [0107_binary_tree_level_order_traversal_ii.py](python/solutions/0107_binary_tree_level_order_traversal_ii.py) |
| 110 | [Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) | Easy | post-order height computation that returns -1 as soon as an imbalance is found | [0110_balanced_binary_tree.py](python/solutions/0110_balanced_binary_tree.py) |
| 111 | [Minimum Depth of Binary Tree](https://leetcode.com/problems/minimum-depth-of-binary-tree/) | Easy | level-order BFS, returning the depth of the first leaf reached | [0111_minimum_depth_of_binary_tree.py](python/solutions/0111_minimum_depth_of_binary_tree.py) |
| 113 | [Path Sum II](https://leetcode.com/problems/path-sum-ii/) | Medium | DFS carrying the running path and remaining sum, recording at matching leaves | [0113_path_sum_ii.py](python/solutions/0113_path_sum_ii.py) |
| 115 | [Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/) | Hard | DP over prefixes of t, scanning s right-to-left so each | [0115_distinct_subsequences.py](python/solutions/0115_distinct_subsequences.py) |
| 116 | [Populating Next Right Pointers in Each Node](https://leetcode.com/problems/populating-next-right-pointers-in-each-node/) | Medium | walk down the left edge; on each level, link every node's | [0116_populating_next_right_pointers_in_each_node.py](python/solutions/0116_populating_next_right_pointers_in_each_node.py) |
| 118 | [Pascal's Triangle](https://leetcode.com/problems/pascals-triangle/) | Easy | each row starts and ends with 1; interior entries are the | [0118_pascals_triangle.py](python/solutions/0118_pascals_triangle.py) |
| 119 | [Pascal's Triangle II](https://leetcode.com/problems/pascals-triangle-ii/) | Easy | update a single row in place from right to left, so each | [0119_pascals_triangle_ii.py](python/solutions/0119_pascals_triangle_ii.py) |
| 131 | [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | Medium | backtrack over cut positions, extending the current piece | [0131_palindrome_partitioning.py](python/solutions/0131_palindrome_partitioning.py) |
| 132 | [Palindrome Partitioning II](https://leetcode.com/problems/palindrome-partitioning-ii/) | Hard | DP where cuts[i] is the answer for the prefix s[:i]; expand | [0132_palindrome_partitioning_ii.py](python/solutions/0132_palindrome_partitioning_ii.py) |
| 140 | [Word Break II](https://leetcode.com/problems/word-break-ii/) | Hard | memoised recursion on the suffix start index; try each | [0140_word_break_ii.py](python/solutions/0140_word_break_ii.py) |
| 142 | [Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | Medium | Floyd's tortoise and hare to find a meeting point inside | [0142_linked_list_cycle_ii.py](python/solutions/0142_linked_list_cycle_ii.py) |
| 143 | [Reorder List](https://leetcode.com/problems/reorder-list/) | Medium | find the middle with slow/fast pointers, reverse the second | [0143_reorder_list.py](python/solutions/0143_reorder_list.py) |
| 144 | [Binary Tree Preorder Traversal](https://leetcode.com/problems/binary-tree-preorder-traversal/) | Easy | explicit stack, pushing right before left so left is | [0144_binary_tree_preorder_traversal.py](python/solutions/0144_binary_tree_preorder_traversal.py) |
| 145 | [Binary Tree Postorder Traversal](https://leetcode.com/problems/binary-tree-postorder-traversal/) | Easy | stack of (node, expanded) pairs; an unexpanded node pushes | [0145_binary_tree_postorder_traversal.py](python/solutions/0145_binary_tree_postorder_traversal.py) |
| 147 | [Insertion Sort List](https://leetcode.com/problems/insertion-sort-list/) | Medium | grow a sorted list behind a dummy head; for each node from | [0147_insertion_sort_list.py](python/solutions/0147_insertion_sort_list.py) |
| 152 | [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | Medium | track both the largest and smallest product ending at the | [0152_maximum_product_subarray.py](python/solutions/0152_maximum_product_subarray.py) |
| 154 | [Find Minimum in Rotated Sorted Array II](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array-ii/) | Hard | binary search against the right end; when the middle equals | [0154_find_minimum_in_rotated_sorted_array_ii.py](python/solutions/0154_find_minimum_in_rotated_sorted_array_ii.py) |
| 160 | [Intersection of Two Linked Lists](https://leetcode.com/problems/intersection-of-two-linked-lists/) | Easy | walk both lists, switching each pointer to the other list's | [0160_intersection_of_two_linked_lists.py](python/solutions/0160_intersection_of_two_linked_lists.py) |
| 164 | [Maximum Gap](https://leetcode.com/problems/maximum-gap/) | Medium | pigeonhole buckets of width (max-min)/(n-1); the maximum | [0164_maximum_gap.py](python/solutions/0164_maximum_gap.py) |
| 165 | [Compare Version Numbers](https://leetcode.com/problems/compare-version-numbers/) | Medium | compare revision by revision as integers, treating missing | [0165_compare_version_numbers.py](python/solutions/0165_compare_version_numbers.py) |
| 166 | [Fraction to Recurring Decimal](https://leetcode.com/problems/fraction-to-recurring-decimal/) | Medium | long division; remember the position where each remainder | [0166_fraction_to_recurring_decimal.py](python/solutions/0166_fraction_to_recurring_decimal.py) |
| 168 | [Excel Sheet Column Title](https://leetcode.com/problems/excel-sheet-column-title/) | Easy | base-26 conversion, subtracting 1 before each digit because | [0168_excel_sheet_column_title.py](python/solutions/0168_excel_sheet_column_title.py) |
| 171 | [Excel Sheet Column Number](https://leetcode.com/problems/excel-sheet-column-number/) | Easy | read the title as a base-26 number with digits a=1..Z=26 | [0171_excel_sheet_column_number.py](python/solutions/0171_excel_sheet_column_number.py) |
| 174 | [Dungeon Game](https://leetcode.com/problems/dungeon-game/) | Hard | DP backwards from the princess: each cell needs enough | [0174_dungeon_game.py](python/solutions/0174_dungeon_game.py) |
| 179 | [Largest Number](https://leetcode.com/problems/largest-number/) | Medium | sort the decimal strings so that a precedes b exactly when | [0179_largest_number.py](python/solutions/0179_largest_number.py) |
| 187 | [Repeated DNA Sequences](https://leetcode.com/problems/repeated-dna-sequences/) | Medium | slide a 10-character window, remembering seen windows and | [0187_repeated_dna_sequences.py](python/solutions/0187_repeated_dna_sequences.py) |
| 204 | [Count Primes](https://leetcode.com/problems/count-primes/) | Medium | sieve of Eratosthenes over a bytearray, crossing out | [0204_count_primes.py](python/solutions/0204_count_primes.py) |
| 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy | walk the list once, flipping each next pointer to the | [0206_reverse_linked_list.py](python/solutions/0206_reverse_linked_list.py) |
| 213 | [House Robber II](https://leetcode.com/problems/house-robber-ii/) | Medium | the first and last houses cannot both be taken, so solve | [0213_house_robber_ii.py](python/solutions/0213_house_robber_ii.py) |
| 214 | [Shortest Palindrome](https://leetcode.com/problems/shortest-palindrome/) | Hard | KMP prefix function on s + '#' + reversed(s); its last | [0214_shortest_palindrome.py](python/solutions/0214_shortest_palindrome.py) |
| 216 | [Combination Sum III](https://leetcode.com/problems/combination-sum-iii/) | Medium | backtrack over increasing digits, pruning when the | [0216_combination_sum_iii.py](python/solutions/0216_combination_sum_iii.py) |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | compare the array's length with the size of its set | [0217_contains_duplicate.py](python/solutions/0217_contains_duplicate.py) |
| 218 | [the Skyline Problem](https://leetcode.com/problems/the-skyline-problem/) | Hard | sweep building edges left to right -- starts push their | [0218_the_skyline_problem.py](python/solutions/0218_the_skyline_problem.py) |
| 220 | [Contains Duplicate III](https://leetcode.com/problems/contains-duplicate-iii/) | Hard | sliding window with buckets of width valueDiff + 1; only the | [0220_contains_duplicate_iii.py](python/solutions/0220_contains_duplicate_iii.py) |
| 223 | [Rectangle Area](https://leetcode.com/problems/rectangle-area/) | Medium | add both areas and subtract their overlap, if any | [0223_rectangle_area.py](python/solutions/0223_rectangle_area.py) |
| 225 | [Implement Stack Using Queues](https://leetcode.com/problems/implement-stack-using-queues/) | Easy | after each push, rotate the queue so the newest element | [0225_implement_stack_using_queues.py](python/solutions/0225_implement_stack_using_queues.py) |
| 227 | [Basic Calculator II](https://leetcode.com/problems/basic-calculator-ii/) | Medium | one pass keeping the last term; * and / fold into it, | [0227_basic_calculator_ii.py](python/solutions/0227_basic_calculator_ii.py) |
| 229 | [Majority Element II](https://leetcode.com/problems/majority-element-ii/) | Medium | Boyer-Moore vote with two candidates, then a counting | [0229_majority_element_ii.py](python/solutions/0229_majority_element_ii.py) |
| 231 | [Power of Two](https://leetcode.com/problems/power-of-two/) | Easy | a positive power of two has exactly one set bit, so | [0231_power_of_two.py](python/solutions/0231_power_of_two.py) |
| 232 | [Implement Queue Using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | Easy | push onto the inbox stack; when the outbox is empty, | [0232_implement_queue_using_stacks.py](python/solutions/0232_implement_queue_using_stacks.py) |
| 233 | [Number of Digit One](https://leetcode.com/problems/number-of-digit-one/) | Hard | count contributions place by place; for each decimal | [0233_number_of_digit_one.py](python/solutions/0233_number_of_digit_one.py) |
| 234 | [Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) | Easy | find the midpoint with fast/slow pointers, reverse the | [0234_palindrome_linked_list.py](python/solutions/0234_palindrome_linked_list.py) |
| 235 | [Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | Medium | walk down from the root; go left or right while both | [0235_lowest_common_ancestor_of_a_binary_search_tree.py](python/solutions/0235_lowest_common_ancestor_of_a_binary_search_tree.py) |
| 237 | [Delete Node in a Linked List](https://leetcode.com/problems/delete-node-in-a-linked-list/) | Medium | copy the next node's value over this one and unlink the | [0237_delete_node_in_a_linked_list.py](python/solutions/0237_delete_node_in_a_linked_list.py) |
| 239 | [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Hard | a monotonic decreasing deque of indices; its front is | [0239_sliding_window_maximum.py](python/solutions/0239_sliding_window_maximum.py) |
| 240 | [Search a 2d Matrix II](https://leetcode.com/problems/search-a-2d-matrix-ii/) | Medium | start at the top-right corner; too big means move left, | [0240_search_a_2d_matrix_ii.py](python/solutions/0240_search_a_2d_matrix_ii.py) |
| 241 | [Different Ways to Add Parentheses](https://leetcode.com/problems/different-ways-to-add-parentheses/) | Medium | split at each operator and combine the memoized results | [0241_different_ways_to_add_parentheses.py](python/solutions/0241_different_ways_to_add_parentheses.py) |
| 243 | [Shortest Word Distance](https://leetcode.com/problems/shortest-word-distance/) | Easy | one pass remembering the latest index of each word and | [0243_shortest_word_distance.py](python/solutions/0243_shortest_word_distance.py) |
| 246 | [Strobogrammatic Number](https://leetcode.com/problems/strobogrammatic-number/) | Easy | two pointers from both ends; each pair must be a digit | [0246_strobogrammatic_number.py](python/solutions/0246_strobogrammatic_number.py) |
| 247 | [Strobogrammatic Number II](https://leetcode.com/problems/strobogrammatic-number-ii/) | Medium | build outward from the centre, wrapping shorter strings | [0247_strobogrammatic_number_ii.py](python/solutions/0247_strobogrammatic_number_ii.py) |
| 249 | [Group Shifted Strings](https://leetcode.com/problems/group-shifted-strings/) | Medium | hash each string by its tuple of gaps between consecutive | [0249_group_shifted_strings.py](python/solutions/0249_group_shifted_strings.py) |
| 250 | [Count Univalue Subtrees](https://leetcode.com/problems/count-univalue-subtrees/) | Medium | post-order traversal returning whether the subtree is | [0250_count_univalue_subtrees.py](python/solutions/0250_count_univalue_subtrees.py) |
| 251 | [Flatten 2d Vector](https://leetcode.com/problems/flatten-2d-vector/) | Medium | keep row/column pointers and advance past exhausted or | [0251_flatten_2d_vector.py](python/solutions/0251_flatten_2d_vector.py) |
| 252 | [Meeting Rooms](https://leetcode.com/problems/meeting-rooms/) | Easy | sort by start time and check each meeting starts no | [0252_meeting_rooms.py](python/solutions/0252_meeting_rooms.py) |
| 253 | [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) | Medium | sweep start and end times separately; a meeting starting | [0253_meeting_rooms_ii.py](python/solutions/0253_meeting_rooms_ii.py) |
| 256 | [Paint House](https://leetcode.com/problems/paint-house/) | Medium | dynamic programming keeping, per colour, the cheapest | [0256_paint_house.py](python/solutions/0256_paint_house.py) |
| 257 | [Binary Tree Paths](https://leetcode.com/problems/binary-tree-paths/) | Easy | depth-first walk carrying the path so far, recording it | [0257_binary_tree_paths.py](python/solutions/0257_binary_tree_paths.py) |
| 259 | [3Sum Smaller](https://leetcode.com/problems/3sum-smaller/) | Medium | sort, fix the first element, then sweep two pointers; | [0259_3sum_smaller.py](python/solutions/0259_3sum_smaller.py) |
| 261 | [Graph Valid Tree](https://leetcode.com/problems/graph-valid-tree/) | Medium | a tree has exactly n - 1 edges and is connected; check | [0261_graph_valid_tree.py](python/solutions/0261_graph_valid_tree.py) |
| 264 | [Ugly Number II](https://leetcode.com/problems/ugly-number-ii/) | Medium | build the sequence in order, each term the smallest | [0264_ugly_number_ii.py](python/solutions/0264_ugly_number_ii.py) |
| 266 | [Palindrome Permutation](https://leetcode.com/problems/palindrome-permutation/) | Easy | a palindrome allows at most one character with an odd count | [0266_palindrome_permutation.py](python/solutions/0266_palindrome_permutation.py) |
| 267 | [Palindrome Permutation II](https://leetcode.com/problems/palindrome-permutation-ii/) | Medium | if more than one character has an odd count there are | [0267_palindrome_permutation_ii.py](python/solutions/0267_palindrome_permutation_ii.py) |
| 268 | [Missing Number](https://leetcode.com/problems/missing-number/) | Easy | XOR every index and every value; pairs cancel, leaving | [0268_missing_number.py](python/solutions/0268_missing_number.py) |
| 269 | [Alien Dictionary](https://leetcode.com/problems/alien-dictionary/) | Hard | edges from the first differing letters of adjacent words, then Kahn topological sort; a... | [0269_alien_dictionary.py](python/solutions/0269_alien_dictionary.py) |
| 270 | [Closest Binary Search Tree Value](https://leetcode.com/problems/closest-binary-search-tree-value/) | Easy | walk down the search path, tracking the best value seen; the closest value must lie on ... | [0270_closest_binary_search_tree_value.py](python/solutions/0270_closest_binary_search_tree_value.py) |
| 271 | [Encode And Decode Strings](https://leetcode.com/problems/encode-and-decode-strings/) | Medium | prefix each string with its length and a '#' delimiter, so any characters survive the r... | [0271_encode_and_decode_strings.py](python/solutions/0271_encode_and_decode_strings.py) |
| 273 | [Integer to English Words](https://leetcode.com/problems/integer-to-english-words/) | Hard | split into groups of three digits; render each group with ones/teens/tens words and app... | [0273_integer_to_english_words.py](python/solutions/0273_integer_to_english_words.py) |
| 275 | [H-Index II](https://leetcode.com/problems/h-index-ii/) | Medium | binary search for the first position where citations[i] >= n - i; the answer is n minus... | [0275_h_index_ii.py](python/solutions/0275_h_index_ii.py) |
| 276 | [Paint Fence](https://leetcode.com/problems/paint-fence/) | Medium | DP tracking paint jobs ending in two same colours vs a different colour; each step exte... | [0276_paint_fence.py](python/solutions/0276_paint_fence.py) |
| 278 | [First Bad Version](https://leetcode.com/problems/first-bad-version/) | Easy | binary search for the leftmost version the API reports as bad | [0278_first_bad_version.py](python/solutions/0278_first_bad_version.py) |
| 279 | [Perfect Squares](https://leetcode.com/problems/perfect-squares/) | Medium | DP where dp[x] is the best count for x, extending by one square at a time | [0279_perfect_squares.py](python/solutions/0279_perfect_squares.py) |
| 280 | [Wiggle Sort](https://leetcode.com/problems/wiggle-sort/) | Medium | one pass swapping each adjacent pair that breaks the required up/down pattern for its i... | [0280_wiggle_sort.py](python/solutions/0280_wiggle_sort.py) |
| 283 | [Move Zeroes](https://leetcode.com/problems/move-zeroes/) | Easy | a write pointer compacts non-zero values to the front, then the tail is filled with zeroes | [0283_move_zeroes.py](python/solutions/0283_move_zeroes.py) |
| 284 | [Peeking Iterator](https://leetcode.com/problems/peeking-iterator/) | Medium | keep one element of lookahead buffered; next() returns the buffer and refills it | [0284_peeking_iterator.py](python/solutions/0284_peeking_iterator.py) |
| 285 | [Inorder Successor in BST](https://leetcode.com/problems/inorder-successor-in-bst/) | Medium | walk from the root; whenever we go left, that node is a candidate successor, and going ... | [0285_inorder_successor_in_bst.py](python/solutions/0285_inorder_successor_in_bst.py) |
| 286 | [Walls And Gates](https://leetcode.com/problems/walls-and-gates/) | Medium | multi-source BFS starting from every gate at once; the first visit to a room is its sho... | [0286_walls_and_gates.py](python/solutions/0286_walls_and_gates.py) |
| 287 | [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | Medium | treat values as linked-list pointers; the duplicate is the entrance of the cycle, found... | [0287_find_the_duplicate_number.py](python/solutions/0287_find_the_duplicate_number.py) |
| 296 | [Best Meeting Point](https://leetcode.com/problems/best-meeting-point/) | Hard | rows and columns separate; the median of the home rows (and of the home columns) minimi... | [0296_best_meeting_point.py](python/solutions/0296_best_meeting_point.py) |
| 297 | [Serialize And Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) | Hard | level-order listing with '#' for missing children, comma-separated; deserialization rep... | [0297_serialize_and_deserialize_binary_tree.py](python/solutions/0297_serialize_and_deserialize_binary_tree.py) |
| 298 | [Binary Tree Longest Consecutive Sequence](https://leetcode.com/problems/binary-tree-longest-consecutive-sequence/) | Medium | DFS carrying the current consecutive run length; reset it whenever the parent-child ste... | [0298_binary_tree_longest_consecutive_sequence.py](python/solutions/0298_binary_tree_longest_consecutive_sequence.py) |
| 299 | [Bulls And Cows](https://leetcode.com/problems/bulls-and-cows/) | Medium | count bulls directly; for the remaining positions, intersect digit frequencies to get cows | [0299_bulls_and_cows.py](python/solutions/0299_bulls_and_cows.py) |
| 301 | [Remove Invalid Parentheses](https://leetcode.com/problems/remove-invalid-parentheses/) | Hard | count the minimum left/right removals needed, then DFS choosing which to drop, pruning ... | [0301_remove_invalid_parentheses.py](python/solutions/0301_remove_invalid_parentheses.py) |
| 303 | [Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/) | Easy | prefix sums; each query is one subtraction | [0303_range_sum_query_immutable.py](python/solutions/0303_range_sum_query_immutable.py) |
| 304 | [Range Sum Query 2D - Immutable](https://leetcode.com/problems/range-sum-query-2d-immutable/) | Medium | 2D prefix sums with inclusion-exclusion per query | [0304_range_sum_query_2d_immutable.py](python/solutions/0304_range_sum_query_2d_immutable.py) |
| 305 | [Number of Islands II](https://leetcode.com/problems/number-of-islands-ii/) | Hard | union-find over grid cells; a new land cell adds an island, then merges with each land ... | [0305_number_of_islands_ii.py](python/solutions/0305_number_of_islands_ii.py) |
| 307 | [Range Sum Query - Mutable](https://leetcode.com/problems/range-sum-query-mutable/) | Medium | Fenwick tree; point updates and prefix sums both climb by lowbit steps | [0307_range_sum_query_mutable.py](python/solutions/0307_range_sum_query_mutable.py) |
| 309 | [Best Time to Buy And Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) | Medium | DP over three states per day: holding, just sold (cooling down), and free to buy | [0309_best_time_to_buy_and_sell_stock_with_cooldown.py](python/solutions/0309_best_time_to_buy_and_sell_stock_with_cooldown.py) |
| 310 | [Minimum Height Trees](https://leetcode.com/problems/minimum-height-trees/) | Medium | repeatedly peel leaves layer by layer until at most two nodes remain | [0310_minimum_height_trees.py](python/solutions/0310_minimum_height_trees.py) |
| 312 | [Burst Balloons](https://leetcode.com/problems/burst-balloons/) | Hard | interval DP choosing which balloon bursts last in each open interval, with sentinel 1s ... | [0312_burst_balloons.py](python/solutions/0312_burst_balloons.py) |
| 314 | [Binary Tree Vertical Order Traversal](https://leetcode.com/problems/binary-tree-vertical-order-traversal/) | Medium | BFS tagging each node with its column offset; BFS order gives top-to-bottom within a co... | [0314_binary_tree_vertical_order_traversal.py](python/solutions/0314_binary_tree_vertical_order_traversal.py) |
| 315 | [Count of Smaller Numbers After Self](https://leetcode.com/problems/count-of-smaller-numbers-after-self/) | Hard | scan right to left over coordinate-compressed values with a Fenwick tree counting value... | [0315_count_of_smaller_numbers_after_self.py](python/solutions/0315_count_of_smaller_numbers_after_self.py) |
| 316 | [Remove Duplicate Letters](https://leetcode.com/problems/remove-duplicate-letters/) | Medium | monotonic stack; pop a larger letter only if it occurs again later, and skip letters al... | [0316_remove_duplicate_letters.py](python/solutions/0316_remove_duplicate_letters.py) |
| 317 | [Shortest Distance from All Buildings](https://leetcode.com/problems/shortest-distance-from-all-buildings/) | Hard | BFS from each building, accumulating distances and reach counts on empty cells; answer ... | [0317_shortest_distance_from_all_buildings.py](python/solutions/0317_shortest_distance_from_all_buildings.py) |
| 318 | [Maximum Product of Word Lengths](https://leetcode.com/problems/maximum-product-of-word-lengths/) | Medium | encode each word as a 26-bit letter mask, keep the longest word per mask, then compare ... | [0318_maximum_product_of_word_lengths.py](python/solutions/0318_maximum_product_of_word_lengths.py) |
| 319 | [Bulb Switcher](https://leetcode.com/problems/bulb-switcher/) | Medium | a bulb ends on iff it has an odd number of divisors, i.e. iff its index is a perfect sq... | [0319_bulb_switcher.py](python/solutions/0319_bulb_switcher.py) |
| 321 | [Create Maximum Number](https://leetcode.com/problems/create-maximum-number/) | Hard | for every split of k between the arrays, take each array's lexicographically largest su... | [0321_create_maximum_number.py](python/solutions/0321_create_maximum_number.py) |
| 323 | [Number of Connected Components in an Undirected Graph](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/) | Medium | union-find with path compression; each successful union reduces the component count by one | [0323_number_of_connected_components_in_an_undirected_graph.py](python/solutions/0323_number_of_connected_components_in_an_undirected_graph.py) |
| 324 | [Wiggle Sort II](https://leetcode.com/problems/wiggle-sort-ii/) | Medium | sort, split into a smaller and a larger half, then interleave both halves in reverse so... | [0324_wiggle_sort_ii.py](python/solutions/0324_wiggle_sort_ii.py) |
| 325 | [Maximum Size Subarray Sum Equals k](https://leetcode.com/problems/maximum-size-subarray-sum-equals-k/) | Medium | scan prefix sums, remembering the earliest index of each sum; a previous prefix equal t... | [0325_maximum_size_subarray_sum_equals_k.py](python/solutions/0325_maximum_size_subarray_sum_equals_k.py) |
| 327 | [Count of Range Sum](https://leetcode.com/problems/count-of-range-sum/) | Hard | merge-sort the prefix sums; while merging two sorted halves, count cross pairs whose di... | [0327_count_of_range_sum.py](python/solutions/0327_count_of_range_sum.py) |
| 328 | [Odd Even Linked List](https://leetcode.com/problems/odd-even-linked-list/) | Medium | walk the list once, splicing nodes onto separate odd and even chains, then join the chains | [0328_odd_even_linked_list.py](python/solutions/0328_odd_even_linked_list.py) |
| 329 | [Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) | Medium | depth-first search from each cell with memoization; a cell's answer is one plus the bes... | [0329_longest_increasing_path_in_a_matrix.py](python/solutions/0329_longest_increasing_path_in_a_matrix.py) |
| 330 | [Patching Array](https://leetcode.com/problems/patching-array/) | Hard | track the smallest unreachable value; absorb array elements that fit, otherwise patch i... | [0330_patching_array.py](python/solutions/0330_patching_array.py) |
| 331 | [Verify Preorder Serialization of a Binary Tree](https://leetcode.com/problems/verify-preorder-serialization-of-a-binary-tree/) | Medium | count open slots, starting with one; each token fills a slot and a real node opens two ... | [0331_verify_preorder_serialization_of_a_binary_tree.py](python/solutions/0331_verify_preorder_serialization_of_a_binary_tree.py) |
| 332 | [Reconstruct Itinerary](https://leetcode.com/problems/reconstruct-itinerary/) | Hard | Hierholzer's algorithm on the directed multigraph, always taking the smallest remaining... | [0332_reconstruct_itinerary.py](python/solutions/0332_reconstruct_itinerary.py) |
| 334 | [Increasing Triplet Subsequence](https://leetcode.com/problems/increasing-triplet-subsequence/) | Medium | keep the smallest value seen and the smallest possible middle value; anything larger th... | [0334_increasing_triplet_subsequence.py](python/solutions/0334_increasing_triplet_subsequence.py) |
| 335 | [Self Crossing](https://leetcode.com/problems/self-crossing/) | Hard | only the last few segments can be hit, so check the three geometric crossing patterns a... | [0335_self_crossing.py](python/solutions/0335_self_crossing.py) |
| 336 | [Palindrome Pairs](https://leetcode.com/problems/palindrome-pairs/) | Hard | index words by their reverse; for each word, split it at every point and match a palind... | [0336_palindrome_pairs.py](python/solutions/0336_palindrome_pairs.py) |
| 337 | [House Robber III](https://leetcode.com/problems/house-robber-iii/) | Medium | post-order DP returning, per node, the best total when the node is robbed and when it i... | [0337_house_robber_iii.py](python/solutions/0337_house_robber_iii.py) |
| 338 | [Counting Bits](https://leetcode.com/problems/counting-bits/) | Easy | reuse the count of i with its lowest set bit cleared, plus one | [0338_counting_bits.py](python/solutions/0338_counting_bits.py) |
| 340 | [Longest Substring with At Most K Distinct Characters](https://leetcode.com/problems/longest-substring-with-at-most-k-distinct-characters/) | Medium | sliding window with per-character counts; shrink from the left whenever the distinct co... | [0340_longest_substring_with_at_most_k_distinct_characters.py](python/solutions/0340_longest_substring_with_at_most_k_distinct_characters.py) |
| 341 | [Flatten Nested List Iterator](https://leetcode.com/problems/flatten-nested-list-iterator/) | Medium | keep a stack of pending items; before each read, expand list items on top until an inte... | [0341_flatten_nested_list_iterator.py](python/solutions/0341_flatten_nested_list_iterator.py) |
| 342 | [Power of Four](https://leetcode.com/problems/power-of-four/) | Easy | a power of four is a positive power of two whose single set bit sits at an even positio... | [0342_power_of_four.py](python/solutions/0342_power_of_four.py) |
| 343 | [Integer Break](https://leetcode.com/problems/integer-break/) | Medium | threes are optimal, so use as many 3s as possible, turning a leftover 1 into a 4 (2 + 2... | [0343_integer_break.py](python/solutions/0343_integer_break.py) |
| 344 | [Reverse String](https://leetcode.com/problems/reverse-string/) | Easy | swap symmetric positions with two pointers moving inward | [0344_reverse_string.py](python/solutions/0344_reverse_string.py) |
| 345 | [Reverse Vowels of a String](https://leetcode.com/problems/reverse-vowels-of-a-string/) | Easy | two pointers swap vowels found from opposite ends | [0345_reverse_vowels_of_a_string.py](python/solutions/0345_reverse_vowels_of_a_string.py) |
| 346 | [Moving Average from Data Stream](https://leetcode.com/problems/moving-average-from-data-stream/) | Easy | keep the window in a deque with a running sum, evicting the oldest value when the windo... | [0346_moving_average_from_data_stream.py](python/solutions/0346_moving_average_from_data_stream.py) |
| 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium | count frequencies, then bucket values by frequency and collect from the highest bucket ... | [0347_top_k_frequent_elements.py](python/solutions/0347_top_k_frequent_elements.py) |
| 348 | [Design Tic-Tac-Toe](https://leetcode.com/problems/design-tic-tac-toe/) | Medium | keep signed counts per row, column and both diagonals (+1 for player 1, -1 for player 2... | [0348_design_tic_tac_toe.py](python/solutions/0348_design_tic_tac_toe.py) |
| 349 | [Intersection of Two Arrays](https://leetcode.com/problems/intersection-of-two-arrays/) | Easy | intersect the two sets of values | [0349_intersection_of_two_arrays.py](python/solutions/0349_intersection_of_two_arrays.py) |
| 350 | [Intersection of Two Arrays II](https://leetcode.com/problems/intersection-of-two-arrays-ii/) | Easy | count one array, then walk the other, emitting and decrementing on each match | [0350_intersection_of_two_arrays_ii.py](python/solutions/0350_intersection_of_two_arrays_ii.py) |
| 351 | [Android Unlock Patterns](https://leetcode.com/problems/android-unlock-patterns/) | Medium | backtrack over dots, allowing a jump over a middle dot only once that dot is already us... | [0351_android_unlock_patterns.py](python/solutions/0351_android_unlock_patterns.py) |
| 352 | [Data Stream as Disjoint Intervals](https://leetcode.com/problems/data-stream-as-disjoint-intervals/) | Hard | keep intervals sorted by start; binary-search the insertion point, then merge with the ... | [0352_data_stream_as_disjoint_intervals.py](python/solutions/0352_data_stream_as_disjoint_intervals.py) |
