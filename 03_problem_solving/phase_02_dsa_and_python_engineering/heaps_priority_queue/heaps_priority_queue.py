import heapq
from math import sqrt
from typing import List

# 1: Source: https://neetcode.io/problems/kth-largest-integer-in-a-stream/history?list=neetcode150&submissionIndex=0


class KthLargest:
    """Maintain the k largest elements in a stream of numbers.

    A min-heap stores the k largest elements seen so far.
    The root of the heap is the kth largest element.
    """

    def __init__(self, k: int, nums: List[int]):
        """Initialize the data structure with k and an initial list of numbers.

        Args:
            k: The position of the largest element to return.
            nums: The initial list of numbers.
        """
        self.k = k
        self.heap = []

        for num in nums:
            heapq.heappush(self.heap, num)
            # Keep only the k largest elements in the heap.
            if len(self.heap) > self.k:
                heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        """Add a new number and return the kth largest element.

        Args:
            val: The new number to add.

        Returns:
            The kth largest element in the stream.
        """
        heapq.heappush(self.heap, val)

        # Remove the smallest element if the heap exceeds size k.
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)

        return self.heap[0]


# 2: Source: https://neetcode.io/problems/last-stone-weight/question?list=neetcode150


def lastStoneWeight(stones: List[int]) -> int:
    """Return the weight of the last remaining stone.

    Use a max-heap to repeatedly select the two heaviest stones.
    If their weights are different, push the difference back
    into the heap. If they are equal, both stones are removed.

    Args:
        stones: A list of positive integers representing stone weights.

    Returns:
        The weight of the last remaining stone, or 0 if no stones remain.

    Time Complexity:
        O(n * log n), where n is the number of stones.

    Space Complexity:
        O(n), for storing the heap.
    """
    heap = []

    # Use negative values to simulate a max-heap.
    for weight in stones:
        heapq.heappush(heap, -weight)

    while len(heap) > 1:
        first = -heapq.heappop(heap)
        second = -heapq.heappop(heap)

        new_weight = first - second

        if new_weight > 0:
            heapq.heappush(heap, -new_weight)

    if len(heap) == 0:
        return 0

    return -heap[0]


# 3: Source: https://neetcode.io/problems/k-closest-points-to-origin/question?list=neetcode150


# A: Direct solution method
def kClosest(points: List[List[int]], k: int) -> List[List[int]]:
    """
    Return the k points closest to the origin using sorting.

    Args:
        points: A list of points represented as [x, y].
        k: The number of closest points to return.

    Returns:
        A list containing the k closest points.

    Time Complexity:
        O(n log n), due to sorting.

    Space Complexity:
        O(n), for the sorted list.
    """
    lst = []
    for point in points:
        x, y = point[0], point[1]
        point_distance = sqrt((x - 0) ** 2 + (y - 0) ** 2)
        point_tuple = (point_distance, point)
        lst.append(point_tuple)
    result = []
    lst = sorted(lst)
    for num in range(k):
        result.append(lst[num][1])
    return result


# B: Solution method using heap
def kClosest_heap(points: List[List[int]], k: int) -> List[List[int]]:
    """
    Return the k points closest to the origin.

    Use a max heap to keep only the k closest points.
    Negative squared distances simulate a max heap using heapq.

    Args:
        points: A list of points represented as [x, y].
        k: The number of closest points to return.

    Returns:
        A list containing the k closest points.

    Time Complexity:
        O(n log k), where n is the number of points.

    Space Complexity:
        O(k), for storing the heap.
    """
    heap = []

    for point in points:
        x, y = point
        point_distance = x**2 + y**2

        # Negative distance makes the largest distance come out first.
        point_tuple = (-point_distance, point)
        heapq.heappush(heap, point_tuple)

        # Keep only the k closest points.
        if len(heap) > k:
            heapq.heappop(heap)

    result = []

    for _ in range(k):
        result.append(heapq.heappop(heap)[1])

    return result


# 4: Source: https://neetcode.io/problems/kth-largest-element-in-an-array/question?list=neetcode150


def findKthLargest(nums: List[int], k: int) -> int:
    """Return the kth largest element in an unsorted list.

    Maintain a min heap containing the k largest elements.
    The smallest element in the heap is the kth largest overall.

    Args:
        nums: A list of integers.
        k: The position of the largest element to find.

    Returns:
        The kth largest element in nums.

    Time Complexity:
        O(n log k), where n is the length of nums.

    Space Complexity:
        O(k), for storing the heap.
    """
    heap = []

    for num in nums:
        # Add the current number to the min heap.
        heapq.heappush(heap, num)

        # Keep only the k largest elements in the heap.
        if len(heap) > k:
            heapq.heappop(heap)

    # Return the smallest element among the k largest elements.
    return heap[0]
