import random
import matplotlib.pyplot as plt
from colour import Color


def get_random_integer():
    return  random.randint(1, 6)

def main():
    
    while True:
        desired_color = input("Enter desired color :\n(ex. firebrick, orange, yellow, forestgreen, cornflowerblue, darkviolet, hotpink, black): ").lower()
        try:
            Color(desired_color.strip()) 
            break
        except:
            print("Invalid color. Try again.")
        
    while True:
        try:
            num_rolls = int(input("Please input the number of rolls desired (must be a positive integer): "))
            if num_rolls > 0:
                break
        except ValueError:
            print("Please enter a valid input.")
            
    
    print("Simulating ", num_rolls, " rolls of two dice.")
    
    #dicitionary for num of each sum and the sum itself
    num_of_each = {
        2: 0,
        3: 0,
        4: 0,
        5: 0,
        6: 0,
        7: 0,
        8: 0,
        9: 0,
        10: 0,
        11: 0,
        12: 0
    }
    
    for num in range(1, num_rolls + 1):
        second_int = get_random_integer()
        first_int = get_random_integer()
        total = first_int + second_int
        num_of_each[total] += 1
        # debug: print("Roll", num, ":", first_int, "+", second_int, "=", total)
        
    #Extracting keys and values
    sum_of_dice = list(num_of_each.keys())
    count = list(num_of_each.values())
    
    #Creating the bar chart
    plt.bar(sum_of_dice, count, color=desired_color)
    
    #Adding labels
    plt.xlabel("Sum")
    plt.ylabel("Count")
    plt.title("Dice Roll Simulator: Sum of two dice rolled.")
    
    plt.xticks(rotation=30)
    plt.ylim(0, num_rolls)
    
    plt.show()      
    
    for key, value in num_of_each.items():
        print(key, ":", value)

if __name__ == "__main__":
    main()

