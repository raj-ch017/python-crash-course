"""
Exercise 1.5: Sectors on a disk

A 16 GB disk is divided into sectors of 512 bytes. Calculate how many sectors
it has.
"""

disk_size = 16*1024*1024*1024
sector_size = 512
sector_amount = disk_size/sector_size

print(sector_amount)
