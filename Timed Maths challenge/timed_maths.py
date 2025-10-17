import random
import time

OPERATORS = ["+","-","*"]
MIN_OPERAND = 3
MAX_OPERAND = 12
TOTAL_PROBLEMS = 10
correct_ans = 0

def generator():

    left = random.randint(MIN_OPERAND, MAX_OPERAND)
    right = random.randint(MIN_OPERAND, MAX_OPERAND)
    operator = random.choice(OPERATORS)
    expr = str(left) + " " + operator + " " + str(right)
    answer = eval(expr)
    return expr , answer 

start_time = time.time()

for i in range(TOTAL_PROBLEMS):
    expr , answer = generator()

    guess = input(f"Problem #{i + 1}: {expr} = ")
    if guess == str(answer):
        correct_ans +=1
    
end_time = time.time()
total_time = end_time - start_time

print(f"you scored {correct_ans}/10")
print("Congrats you finished in", total_time)
