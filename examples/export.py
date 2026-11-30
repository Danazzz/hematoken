"""Write a sample CSV report. Usage: python3 examples/export.py 2 7"""
import csv
import sys


def write_report(stream, values):
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["entries", "total"])
    writer.writerow([len(values), sum(values)])


if __name__ == "__main__":
    write_report(sys.stdout, [int(arg) for arg in sys.argv[1:]])
