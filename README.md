# DSA Practice

Python solutions for data structures, algorithms, and LeetCode practice problems.
The repository is organized by topic so related patterns are easy to review together.

## Repository Structure

```text
.
├── arrays/
│   ├── lc_1_two_sum.py
│   ├── lc_15_3_sum.py
│   ├── lc_39_combination_sum.py
│   ├── lc_46_permutations.py
│   ├── lc_78_subsets.py
│   ├── lc_877_stone_game.py
│   ├── lc_1140_stone_game_II.py
│   ├── lc_1291_sequential_digits.py
│   ├── lc_1331_rank_transform_of_an_array.py
│   ├── lc_1352_product_of_last_k_numbers.py
│   ├── lc_1357_apply_discount_every_n_orders.py
│   ├── lc_1385_find_the_distance_value_between_two_arrays.py
│   ├── lc_1406_stone_game_III.py
│   ├── lc_1464_maximum_product_of_two_elements_in_an_array.py
│   ├── lc_1477_find_two_non_overlapping_sub_arrays_each_with_target_sum.py
│   ├── lc_1510_stone_game_IV.py
│   ├── lc_1524_number_of_subarray_with_odd_sum.py
│   ├── lc_1658_minimum_operations_to_reduce_x_to_zero.py
│   ├── lc_1882_process_tasks_using_servers.py
│   ├── lc_1961_check_if_string_is_a_prefix_of_array.py
│   ├── lc_1979_greatest_common_divisor_of_array.py
│   ├── lc_2069_walking_robot_simulation_II.py
│   ├── lc_2091_removing_minimum_and_maximum.py
│   ├── lc_2097_valid_arrangement_of_pairs.py
│   ├── lc_2256_minimum_average_difference.py
│   ├── lc_2295_replace_elements_in_an_array.py
│   ├── lc_2574_left_and_right_sum_differences.py
│   ├── lc_2948_make_lexicographically_smallest_array_by_swapping_elements.py
│   ├── lc_3069_distribute_elements_into_two_arrays_I.py
│   ├── lc_3105_longest_strictly_increasing_or_strictly_decreasing_subarray.py
│   ├── lc_3364_minimum_positive_sum_subarray.py
│   ├── lc_3411_maximum_subarray_with_equal_products.py
│   ├── lc_3483_unique-3-digit-even-numbers.py
│   ├── lc_3524_find_x_value_of_array_I.py
│   ├── lc_3550_smallest_index_with_digit_sum_equal_to_index.py
│   ├── lc_3551_minimum_swaps_to_sort_by_digit_sum.py
│   ├── lc_3689_maximum_total_subarray_value_I.py
│   ├── lc_3731_find_missing_elements.py
│   ├── lc_3732_maximum_product_of_three_elements_after_one_replacement.py
│   ├── lc_3736_minimum_moves_to_equal_array_III.py
│   ├── lc_3738_longest_non_decreasing_subarray_after_replacing_at_most_one_element.py
│   ├── lc_3872_longest_arithmetic_sequence_after_changing_at_most_one_element.py
│   ├── lc_3903_smallest_stable_index_I.py
│   ├── lc_3904_smallest_stable_index_II.py
│   ├── lc_3942_minimum_operations_to_sort_a_permutation.py
│   ├── lc_462_minimum_moves_to_equal_array_elements_II.py
│   └── lc_3693_climbing_stairs_II.py
├── binary-search/
│   └── lc_154_rotated_sorted_arrayII.py
├── binary-trees/
│   ├── lc_94_binary_tree_inorder_traversal.py
│   ├── lc_95_unique_binary_search_trees_II.py
│   ├── lc_96_unique_binary_search_trees.py
│   ├── lc_98_validate_binary_search_tree.py
│   ├── lc_99_recover_binary_search_tree.py
│   ├── lc_100_same_tree.py
│   ├── lc_101_symmetric_tree.py
│   ├── lc_2196_create_binary_trees_from_description.py
│   └── lc_2265_count_nodes_equal_to_average_of_subtree.py
├── DSA quest/
│   ├── Array I/
│   │   ├── Q1.py
│   │   ├── Q2.py
│   │   └── Q3.py
│   ├── Array II/
│   │   ├── Q1.py
│   │   ├── Q2.py
│   │   └── Q3.py
│   ├── Monotonic Stack I/
│   │   ├── Q1.py
│   │   ├── Q2.py
│   │   └── Q3.py
│   └── Stack /
│       ├── Q1.py
│       ├── Q2.py
│       └── Q3.py
├── strings/
│   ├── lc_20_valid_parentheses.py
│   ├── lc_22_generate_parentheses.py
│   ├── lc_32_longest_valid_parentheses.py
│   ├── lc_97_interleaving_strings.py
│   ├── lc_678_valid_parentheses_string.py
│   ├── lc_856_score_of_parentheses.py
│   ├── lc_921_minimum_add_to_make_parentheses_valid.py
│   ├── lc_1021_remove_outermost_parentheses.py
│   ├── lc_1111_maximum_nesting_depth_of_two_valid_parentheses_strings.py
│   ├── lc_1202_smallest_string_with_swaps.py
│   ├── lc_1520_maximum_number_of_non_overlapping_substrings.py
│   ├── lc_1541_minimum_insertions_to_balance_a_parentheses_string.py
│   ├── lc_1807_evaluate_the_bracket_pairs_of_a_string.py
│   ├── lc_1844_replace_all_digits_with_characters.py
│   ├── lc_2086_minimum_number_of_buckets_to_feed_hamsters.py
│   ├── lc_2124_check_if_all_A's_appear_before_all_B's.py
│   ├── lc_2243_calculate_digit_sum_of_a_string.py
│   ├── lc_2262_total_appeal_of_a_string.py
│   ├── lc_2301_match_substring_after_replacement.py
│   ├── lc_2914_minimum_number_of_changes_to_make_binary_string_beautiful.py
│   ├── lc_3014_minimum_number_of_pushes_to_type_word_I.py
│   ├── lc_3090_maximum_length_substring.py
│   ├── lc_3345_smallest_divisible_digit_product_I.py
│   ├── lc_3498_reverse_degree_of_a_string.py
│   ├── lc_3517_smallest_palindromic_rearrangement_I.py
│   ├── lc_3545_minimum_deletions_for_at_most_k_distinct_characters.py
│   ├── lc_3561_resulting_string_after_subsequent_removals.py
│   ├── lc_3612_process_string_with_special_operations.py
│   ├── lc_3884_first_matching_character_from_both_ends.py
│   ├── lc_3983_subsequence_after_one_replacement.py
│   └── lc_3751_total_waviness_of_numbers_in_range_I.py
├── lc_1190_reverse_substrings_between_each_pair_of_parentheses.py
├── lc_1201_ugly_number_III.py
├── lc_1614_maximum_nesting_depth_of_the_parantheses.py
├── lc_2409_count_days_spent_together.py
├── lc_3360_stone_removal_game.py
├── lc_3723_maximise_sum_of_squares_of_digits.py
├── lc_3727_maximum _alternating_sum_of_squares.py
├── lc_3789_minimum_cost_to_acquire_required_items.py
├── lc_836_rectangle_overlap.py
├── lc_1288_remove_covered_intervals.py
├── lc_1401_circles_and_rectangles_overlapping.py
├── lc_1621_number_of_sets_of_k_overlapping_line_segments.py
├── lc_3336_subsequences_with_equal_gcd.py
├── lc_3622_check_divisibility_by_digit_sum_and_product.py
├── lc_3754_concatenate_non_zero_digits_and_multiply_by_sum_I.py
├── lc_3756_concatenate_non_zero_digits_and_multiply_by_sum_II.py
├── lc_3870_count_commas_in_range_I.py
├── lc_3871_count_commas_in_range_II.py
└── practice.ipynb
```

## Solved Problems

### Arrays

| File | Problem |
| --- | --- |
| `arrays/lc_1_two_sum.py` | LeetCode 1: Two Sum |
| `arrays/lc_15_3_sum.py` | LeetCode 15: 3Sum |
| `arrays/lc_39_combination_sum.py` | LeetCode 39: Combination Sum |
| `arrays/lc_46_permutations.py` | LeetCode 46: Permutations |
| `arrays/lc_78_subsets.py` | LeetCode 78: Subsets |
| `arrays/lc_877_stone_game.py` | LeetCode 877: Stone Game |
| `arrays/lc_1140_stone_game_II.py` | LeetCode 1140: Stone Game II |
| `arrays/lc_1291_sequential_digits.py` | LeetCode 1291: Sequential Digits |
| `arrays/lc_1331_rank_transform_of_an_array.py` | LeetCode 1331: Rank Transform of an Array |
| `arrays/lc_1352_product_of_last_k_numbers.py` | LeetCode 1352: Product of the Last K Numbers |
| `arrays/lc_1357_apply_discount_every_n_orders.py` | LeetCode 1357: Apply Discount Every n Orders |
| `arrays/lc_1385_find_the_distance_value_between_two_arrays.py` | LeetCode 1385: Find the Distance Value Between Two Arrays |
| `arrays/lc_1406_stone_game_III.py` | LeetCode 1406: Stone Game III |
| `arrays/lc_1464_maximum_product_of_two_elements_in_an_array.py` | LeetCode 1464: Maximum Product of Two Elements in an Array |
| `arrays/lc_1477_find_two_non_overlapping_sub_arrays_each_with_target_sum.py` | LeetCode 1477: Find Two Non-overlapping Sub-arrays Each With Target Sum |
| `arrays/lc_1510_stone_game_IV.py` | LeetCode 1510: Stone Game IV |
| `arrays/lc_1524_number_of_subarray_with_odd_sum.py` | LeetCode 1524: Number of Sub-arrays With Odd Sum |
| `arrays/lc_1658_minimum_operations_to_reduce_x_to_zero.py` | LeetCode 1658: Minimum Operations to Reduce X to Zero |
| `arrays/lc_1882_process_tasks_using_servers.py` | LeetCode 1882: Process Tasks Using Servers |
| `arrays/lc_1961_check_if_string_is_a_prefix_of_array.py` | LeetCode 1961: Check If String Is a Prefix of Array |
| `arrays/lc_1979_greatest_common_divisor_of_array.py` | LeetCode 1979: Find Greatest Common Divisor of Array |
| `arrays/lc_2069_walking_robot_simulation_II.py` | LeetCode 2069: Walking Robot Simulation II |
| `arrays/lc_2091_removing_minimum_and_maximum.py` | LeetCode 2091: Removing Minimum and Maximum From Array |
| `arrays/lc_2097_valid_arrangement_of_pairs.py` | LeetCode 2097: Valid Arrangement of Pairs |
| `arrays/lc_2256_minimum_average_difference.py` | LeetCode 2256: Minimum Average Difference |
| `arrays/lc_2295_replace_elements_in_an_array.py` | LeetCode 2295: Replace Elements in an Array |
| `arrays/lc_2574_left_and_right_sum_differences.py` | LeetCode 2574: Left and Right Sum Differences |
| `arrays/lc_2948_make_lexicographically_smallest_array_by_swapping_elements.py` | LeetCode 2948: Make Lexicographically Smallest Array by Swapping Elements |
| `arrays/lc_3069_distribute_elements_into_two_arrays_I.py` | LeetCode 3069: Distribute Elements Into Two Arrays I |
| `arrays/lc_3105_longest_strictly_increasing_or_strictly_decreasing_subarray.py` | LeetCode 3105: Longest Strictly Increasing or Strictly Decreasing Subarray |
| `arrays/lc_3364_minimum_positive_sum_subarray.py` | LeetCode 3364: Minimum Positive Sum Subarray |
| `arrays/lc_3411_maximum_subarray_with_equal_products.py` | LeetCode 3411: Maximum Subarray With Equal Products |
| `arrays/lc_3483_unique-3-digit-even-numbers.py` | LeetCode 3483: Unique 3-Digit Even Numbers |
| `arrays/lc_3524_find_x_value_of_array_I.py` | LeetCode 3524: Find X Value of Array I |
| `arrays/lc_3550_smallest_index_with_digit_sum_equal_to_index.py` | LeetCode 3550: Smallest Index With Digit Sum Equal to Index |
| `arrays/lc_3551_minimum_swaps_to_sort_by_digit_sum.py` | LeetCode 3551: Minimum Swaps to Sort by Digit Sum |
| `arrays/lc_3689_maximum_total_subarray_value_I.py` | LeetCode 3689: Maximum Total Subarray Value I |
| `arrays/lc_3731_find_missing_elements.py` | LeetCode 3731: Find Missing Elements |
| `arrays/lc_3732_maximum_product_of_three_elements_after_one_replacement.py` | LeetCode 3732: Maximum Product of Three Elements After One Replacement |
| `arrays/lc_3736_minimum_moves_to_equal_array_III.py` | LeetCode 3736: Minimum Moves to Equal Array Elements III |
| `arrays/lc_3738_longest_non_decreasing_subarray_after_replacing_at_most_one_element.py` | LeetCode 3738: Longest Non-Decreasing Subarray After Replacing At Most One Element |
| `arrays/lc_3872_longest_arithmetic_sequence_after_changing_at_most_one_element.py` | LeetCode 3872: Longest Arithmetic Sequence After Changing At Most One Element |
| `arrays/lc_3903_smallest_stable_index_I.py` | LeetCode 3903: Smallest Stable Index I |
| `arrays/lc_3904_smallest_stable_index_II.py` | LeetCode 3904: Smallest Stable Index II |
| `arrays/lc_3942_minimum_operations_to_sort_a_permutation.py` | LeetCode 3942: Minimum Operations to Sort a Permutation |
| `arrays/lc_462_minimum_moves_to_equal_array_elements_II.py` | LeetCode 462: Minimum Moves to Equal Array Elements II |
| `arrays/lc_3693_climbing_stairs_II.py` | LeetCode 3693: Climbing Stairs II |

### Binary Search

| File | Problem |
| --- | --- |
| `binary-search/lc_154_rotated_sorted_arrayII.py` | LeetCode 154: Find Minimum in Rotated Sorted Array II |

### Binary Trees

| File | Problem |
| --- | --- |
| `binary-trees/lc_2196_create_binary_trees_from_description.py` | LeetCode 2196: Create Binary Tree From Descriptions |
| `binary-trees/lc_2265_count_nodes_equal_to_average_of_subtree.py` | LeetCode 2265: Count Nodes Equal to Average of Subtree |
| `binary-trees/lc_94_binary_tree_inorder_traversal.py` | LeetCode 94: Binary Tree Inorder Traversal |
| `binary-trees/lc_95_unique_binary_search_trees_II.py` | LeetCode 95: Unique Binary Search Trees II |
| `binary-trees/lc_96_unique_binary_search_trees.py` | LeetCode 96: Unique Binary Search Trees |
| `binary-trees/lc_98_validate_binary_search_tree.py` | LeetCode 98: Validate Binary Search Tree |
| `binary-trees/lc_99_recover_binary_search_tree.py` | LeetCode 99: Recover Binary Search Tree |
| `binary-trees/lc_100_same_tree.py` | LeetCode 100: Same Tree |
| `binary-trees/lc_101_symmetric_tree.py` | LeetCode 101: Symmetric Tree |

### Strings

| File | Problem |
| --- | --- |
| `strings/lc_20_valid_parentheses.py` | LeetCode 20: Valid Parentheses |
| `strings/lc_22_generate_parentheses.py` | LeetCode 22: Generate Parentheses |
| `strings/lc_32_longest_valid_parentheses.py` | LeetCode 32: Longest Valid Parentheses |
| `strings/lc_97_interleaving_strings.py` | LeetCode 97: Interleaving String |
| `strings/lc_678_valid_parentheses_string.py` | LeetCode 678: Valid Parentheses String |
| `strings/lc_856_score_of_parentheses.py` | LeetCode 856: Score of Parentheses |
| `strings/lc_921_minimum_add_to_make_parentheses_valid.py` | LeetCode 921: Minimum Add to Make Parentheses Valid |
| `strings/lc_1021_remove_outermost_parentheses.py` | LeetCode 1021: Remove Outermost Parentheses |
| `strings/lc_1111_maximum_nesting_depth_of_two_valid_parentheses_strings.py` | LeetCode 1111: Maximum Nesting Depth of Two Valid Parentheses Strings |
| `strings/lc_1202_smallest_string_with_swaps.py` | LeetCode 1202: Smallest String With Swaps |
| `strings/lc_1520_maximum_number_of_non_overlapping_substrings.py` | LeetCode 1520: Maximum Number of Non-Overlapping Substrings |
| `strings/lc_1541_minimum_insertions_to_balance_a_parentheses_string.py` | LeetCode 1541: Minimum Insertions to Balance a Parentheses String |
| `strings/lc_1807_evaluate_the_bracket_pairs_of_a_string.py` | LeetCode 1807: Evaluate the Bracket Pairs of a String |
| `strings/lc_1844_replace_all_digits_with_characters.py` | LeetCode 1844: Replace All Digits With Characters |
| `strings/lc_2086_minimum_number_of_buckets_to_feed_hamsters.py` | LeetCode 2086: Minimum Number of Food Buckets to Feed the Hamsters |
| `strings/lc_2124_check_if_all_A's_appear_before_all_B's.py` | LeetCode 2124: Check if All A's Appear Before All B's |
| `strings/lc_2243_calculate_digit_sum_of_a_string.py` | LeetCode 2243: Calculate Digit Sum of a String |
| `strings/lc_2262_total_appeal_of_a_string.py` | LeetCode 2262: Total Appeal of a String |
| `strings/lc_2301_match_substring_after_replacement.py` | LeetCode 2301: Match Substring After Replacement |
| `strings/lc_2914_minimum_number_of_changes_to_make_binary_string_beautiful.py` | LeetCode 2914: Minimum Number of Changes to Make Binary String Beautiful |
| `strings/lc_3014_minimum_number_of_pushes_to_type_word_I.py` | LeetCode 3014: Minimum Number of Pushes to Type Word I |
| `strings/lc_3090_maximum_length_substring.py` | LeetCode 3090: Maximum Length Substring with Two Occurrences |
| `strings/lc_3345_smallest_divisible_digit_product_I.py` | LeetCode 3345: Smallest Divisible Digit Product I |
| `strings/lc_3498_reverse_degree_of_a_string.py` | LeetCode 3498: Reverse Degree of a String |
| `strings/lc_3517_smallest_palindromic_rearrangement_I.py` | LeetCode 3517: Smallest Palindromic Rearrangement I |
| `strings/lc_3545_minimum_deletions_for_at_most_k_distinct_characters.py` | LeetCode 3545: Minimum Deletions for at Most K Distinct Characters |
| `strings/lc_3561_resulting_string_after_subsequent_removals.py` | LeetCode 3561: Resulting String After Adjacent Removals |
| `strings/lc_3612_process_string_with_special_operations.py` | LeetCode 3612: Process String with Special Operations I |
| `strings/lc_3751_total_waviness_of_numbers_in_range_I.py` | LeetCode 3751: Total Waviness of Numbers in Range I |
| `strings/lc_3884_first_matching_character_from_both_ends.py` | LeetCode 3884: First Matching Character From Both Ends |
| `strings/lc_3983_subsequence_after_one_replacement.py` | LeetCode 3983: Subsequence After One Replacement |

### Miscellaneous LeetCode

| File | Problem |
| --- | --- |
| `lc_836_rectangle_overlap.py` | LeetCode 836: Rectangle Overlap |
| `lc_1190_reverse_substrings_between_each_pair_of_parentheses.py` | LeetCode 1190: Reverse Substrings Between Each Pair of Parentheses |
| `lc_1201_ugly_number_III.py` | LeetCode 1201: Ugly Number III |
| `lc_1288_remove_covered_intervals.py` | LeetCode 1288: Remove Covered Intervals |
| `lc_1401_circles_and_rectangles_overlapping.py` | LeetCode 1401: Circle and Rectangle Overlapping |
| `lc_1614_maximum_nesting_depth_of_the_parantheses.py` | LeetCode 1614: Maximum Nesting Depth of the Parentheses |
| `lc_1621_number_of_sets_of_k_overlapping_line_segments.py` | LeetCode 1621: Number of Sets of K Non-Overlapping Line Segments |
| `lc_2409_count_days_spent_together.py` | LeetCode 2409: Count Days Spent Together |
| `lc_3336_subsequences_with_equal_gcd.py` | LeetCode 3336: Find the Number of Subsequences With Equal GCD |
| `lc_3360_stone_removal_game.py` | LeetCode 3360: Stone Removal Game |
| `lc_3622_check_divisibility_by_digit_sum_and_product.py` | LeetCode 3622: Check Divisibility by Digit Sum and Product |
| `lc_3723_maximise_sum_of_squares_of_digits.py` | LeetCode 3723: Maximise Sum of Squares of Digits |
| `lc_3727_maximum _alternating_sum_of_squares.py` | LeetCode 3727: Maximum Alternating Sum of Squares |
| `lc_3754_concatenate_non_zero_digits_and_multiply_by_sum_I.py` | LeetCode 3754: Concatenate Non-Zero Digits and Multiply by Sum I |
| `lc_3756_concatenate_non_zero_digits_and_multiply_by_sum_II.py` | LeetCode 3756: Concatenate Non-Zero Digits and Multiply by Sum II |
| `lc_3789_minimum_cost_to_acquire_required_items.py` | LeetCode 3789: Minimum Cost to Acquire Required Items |
| `lc_3870_count_commas_in_range_I.py` | LeetCode 3870: Count Commas in Range I |
| `lc_3871_count_commas_in_range_II.py` | LeetCode 3871: Count Commas in Range II |

### DSA Quest

| Folder | Contents |
| --- | --- |
| `DSA quest/Array I/` | Practice questions `Q1.py` to `Q3.py` |
| `DSA quest/Array II/` | Practice questions `Q1.py` to `Q3.py` |
| `DSA quest/Monotonic Stack I/` | Practice questions `Q1.py` to `Q3.py` |
| `DSA quest/Stack /` | Practice questions `Q1.py` to `Q3.py` |


## Naming Convention

LeetCode solution files generally use:

```text
lc_<problem_number>_<problem_slug>.py
```

This keeps files searchable by problem number, title, and topic.
