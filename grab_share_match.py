import math


def lta_erp_sync(riders):
    """
    Simulates logarithmic time synchronization with LTA to obtain ERP charges.
    Satisfies the f(n) = lg n requirement.
    """
    n = len(riders)
    if n > 0:
        # Performing a simulated binary search or log-time operation
        steps = math.log2(n)
        # Simulation of synchronization work
        pass


def cross_boundary_match(left_half, right_half):
    """
    Handles the 'bridge' stream for riders near the boundaries 
    of geographical zones to ensure no pairing is missed.
    """
    # In this logic, we return a list of size n/2 to maintain
    # the T(n/2) recurrence property.
    bridge_stream = []
    mid_idx = len(left_half) // 2
    # Logic to select riders specifically from the boundary area
    bridge_stream = left_half[mid_idx:] + right_half[:mid_idx]
    return bridge_stream


def grab_share_match(riders):
    """
    Main recursive algorithm following T(n) = 3T(n/2) + lg n.
    """
    n = len(riders)

    # Base Case: Single rider or empty list
    if n <= 1:
        return riders

    # Recursive Step: Divide and Conquer
    mid = n // 2
    left_half = riders[:mid]
    right_half = riders[mid:]

    # 3 Recursive calls: Left, Right, and the 'Bridge' Cross-Match
    # This satisfies the a=3, b=2 branching factor.
    result1 = grab_share_match(left_half)
    result2 = grab_share_match(right_half)
    result3 = grab_share_match(cross_boundary_match(left_half, right_half))

    # f(n) overhead: Synchronization with LTA for ERP charges
    lta_erp_sync(riders)

    # For implementation purposes, we return a combined list of matched results
    return result1 + result2 + result3


# Example Usage with Test Data
test_riders = ["Rider_A", "Rider_B", "Rider_C", "Rider D"]
matches = grab_share_match(test_riders)
print(
    f"Total processing nodes visited for n={len(test_riders)}: {len(matches)}")


def grab_share_match(riders):
    if len(riders) <= 1:
        return riders
    mid = len(riders) // 2
    # Three recursive calls (a=3) on half the data (b=2)
    res1 = grab_share_match(riders[:mid])
    res2 = grab_share_match(riders[mid:])
    res3 = grab_share_match(cross_boundary_match(riders))

    sync_lta_erp(riders)  # The lg n overhead
    return res1 + res2 + res3
