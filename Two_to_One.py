# https://www.codewars.com/kata/5656b6906de340bd1b0000ac

def longest(a1, a2):
    # your code
    combined_list = a1 + a2
    no_dupes = set(combined_list)
    finished_list = sorted(no_dupes)
    return "".join(finished_list)