"""
Exercise 2.13: Storage blocks

A filesystem stores files in blocks of 4096 bytes, and a partly filled block
still takes up the full 4096. Return how many bytes a file of a given size
uses on disk.
"""

def calculate_storage(filesize):

    block_size = 4096

    # Use floor division to calculate how many blocks are fully occupied
    full_blocks = filesize//block_size

    # Use the modulo operator to check whether there's any remainder
    partial_block_remainder = filesize%block_size

    # Depending on whether there's a remainder or not, return
    # the total number of bytes required to allocate enough blocks
    # to store your data.

    if partial_block_remainder > 0:
        return (full_blocks + 1) * block_size
    else:
        return full_blocks * block_size


# Should be 4096
print("Run 1")
print(calculate_storage(1),end="\n\n")


# Should be 4096
print("Run 2")
print(calculate_storage(4096),end="\n\n")


# Should be 8192
print("Run 3")
print(calculate_storage(4097),end="\n\n")


# Should be 8192
print("Run 4")
print(calculate_storage(6000),end="\n\n")


# Should be 12288
print("Run 5")
print(calculate_storage(8193))
