#import random
import random

#Global variable used to count duplicate random numbers
retries = 0

def unique_random_ints(how_many, max_num):
    """Return a list of how_many unique randomly generated numbers from
    0 to max_num (inclusive) using seed to initialize the random module"""

    global retries
    # store unique random ints
    numbers = []
    # generating numbers until the list reaches requested size
    while len(numbers) < how_many :
        #Generate a random integer from 0 to max
        rand_num = random.randint(0,max_num)
        #check if random number already exist in the list
        if rand_num in numbers:
            retries += 1   # increment when duplicate is generated
        else:
            # add unique number to list
            numbers.append(rand_num)
    return numbers
if __name__ == "__main__":
    # reed seed value
    seed = int(input())
    # read number of unique rand ints to generate
    how_many = int(input())
    #Read the max possible rand value
    max_num = int(input())
   # Initialize random module using seed value
    random.seed(seed)
    # Generate list of unique random integers
    rand_list = unique_random_ints(how_many, max_num)
    # Display random integers on same line
    for num in rand_list:
        print(num, end=" ")
    # Display retry count
    print(f"retries={retries}")

