def first_bad_version(n):
  if n < 1:
    return -1

  low = 1
  high = n

  while low < high:
    mid = low + (high - low) // 2
    if is_bad_version(mid):
      high = mid
    else:
      low = mid + 1

  return low if is_bad_version(low) else -1


if __name__ == "__main__":
  # Example local test: versions 1..3 good, 4..5 bad -> first bad is 4
  FIRST_BAD = 4

  def is_bad_version(v):
    return v >= FIRST_BAD

  print(first_bad_version(5))