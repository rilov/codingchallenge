# Import the literal_eval library to safely evaluate string input as a Python 
from ast import literal_eval

# Taking input
lists = literal_eval(input())
flat = []
def flatten_lists(lists):
    # Write your code here
    for item in lists:
        if isinstance(item, list):
            flatten_lists(item) # recursive step
        else:
            flat.append(item)
    return flat

# Print the output
print(flatten_lists(lists))
