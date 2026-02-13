import random
players=int(input("Enter number of players: "))
tickets=[]
mc= []

for i in range(players):
    nums = random.sample(range(1, 91), 15)
    nums.sort()
    tickets.append(nums)
    mc.append(0)
    print(f"Player{i+1} Ticket:{nums}")

numbers=list(range(1, 91))
random.shuffle(numbers)

early_five=False

while numbers:
    input("generate number by enter: ")
    n = numbers.pop()
    print("Number called:", n)

    for i in range(players):
        if n in tickets[i]:
            mc[i]+=1

            if mc[i]==5 and early_five==False:
                print(f"Player{i+1} wins Early Five")
                early_five = True

            if mc==15:
                print(f"Player{i+1} wins tambola")
                exit()
