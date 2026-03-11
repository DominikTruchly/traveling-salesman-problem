from typing import List
import unittest
from main import two_opt, k_swap, calculate_tour_length


class TestTSPSolver(unittest.TestCase):
    def setUp(self) -> None:
        """Sets up the initial conditions for the tests."""
        self.distance_matrix: List[List[int]] = [
            [0, 12, 10, 29],
            [12, 0, 20, 15],
            [10, 20, 0, 35],
            [29, 15, 35, 0]]
        self.initial_tour: List[int] = [0, 1, 2, 3]
        self.initial_length: int = 12 + 20 + 35 + 29  # 96
        self.optimal_tour: List[int] = [0, 1, 3, 2]
        self.optimal_length: int = 12 + 15 + 35 + 10  # 72

    def test_calculate_tour_length(self) -> None:
        """Tests the calculate_tour_length function."""
        expected_length: int = self.initial_length
        result: int = calculate_tour_length(
            self.initial_tour, self.distance_matrix)

        self.assertEqual(result, expected_length,
                         "calculate_tour_length should return correct tour length")
    
    def test_calculate_tour_length_single_city(self):
        """Test calculate_tour_length with a single-city tour."""
        single_city_tour = [0]
        single_city_distance_matrix = [[0]]
        result = calculate_tour_length(single_city_tour, single_city_distance_matrix)
        self.assertEqual(result, 0,
                         "calculate_tour_length should return 0 for a single-city tour")

    def test_k_swap(self) -> None:
        """Tests the k_swap function for generating tours with exactly k differing nodes."""
        for k in [2, 3, 4]:
            with self.subTest(k=k):
                # Perform k-swap on the initial tour
                swapped_tour: List[int] = k_swap(self.initial_tour, k=k)

                self.assertEqual(
                    len(swapped_tour),
                    len(self.initial_tour),
                    f"k_swap with k={k} should produce a tour of the same length"
                )

                difference: int = sum(1 for index in range(
                    len(self.initial_tour)) if swapped_tour[index] != self.initial_tour[index])

                self.assertEqual(
                    difference,
                    k,
                    f"k_swap with k={k} should result in exactly {k} differing nodes, but found {difference}"
                )

    def test_two_opt_returns_valid_tour(self):
        """Test that two_opt returns a valid tour with the same cities in a different order."""
        optimized_tour = two_opt(self.initial_tour, self.distance_matrix)
        self.assertCountEqual(optimized_tour, self.initial_tour,
                              "two_opt should return a valid permutation of the optimal tour")

    def test_two_opt(self) -> None:
        """Tests the two_opt function for tour improvement."""
        improved_tour: List[int] = two_opt(
            self.initial_tour, self.distance_matrix)
        improved_length: int = calculate_tour_length(
            improved_tour, self.distance_matrix)
        initial_length: int = calculate_tour_length(
            self.initial_tour, self.distance_matrix)

        self.assertLessEqual(improved_length, initial_length,
                             "two_opt should not produce a longer tour than the initial tour")

        self.assertEqual(len(improved_tour), len(self.initial_tour),
                         "Improved tour should have the same number of nodes as initial tour")

    def test_two_opt_short_tour(self):
        """Test two_opt with a minimal tour of two cities."""
        short_tour = [0, 1]
        short_distance_matrix = [
            [0, 5],
            [5, 0]
        ]
        optimized_tour = two_opt(short_tour, short_distance_matrix)
        self.assertEqual(optimized_tour, short_tour,
                         "two_opt should return the same tour for a minimal input of two cities")

    def test_two_opt_already_optimized(self):
        """Test two_opt with an already optimized tour."""
        result_tour = two_opt(self.optimal_tour, self.distance_matrix)
        result_length = calculate_tour_length(
            result_tour, self.distance_matrix)
        self.assertEqual(result_length, self.optimal_length,
                         "two_opt should return the same optimized tour if the input is already optimal")

    def test_two_opt_single_city(self):
        """Test two_opt with a single-city tour."""
        single_city_tour = [0]
        single_city_distance_matrix = [[0]]
        optimized_tour = two_opt(single_city_tour, single_city_distance_matrix)
        self.assertEqual(optimized_tour, single_city_tour,
                         "two_opt should return the same tour when only one city is present")


if __name__ == "__main__":
    unittest.main()
