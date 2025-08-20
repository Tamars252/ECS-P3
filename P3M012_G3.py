import random
cafe_means = [7, 4, 10]
cafe_devs = [3, 10, 6]
num_days = 300

#Tamar Shuster
#Explore Only goes to each cafeteria
#   for 100 days, records/returns
#   total happiness
def exploreOnly():
    totalHap = 0
    #goes to each cafe for 100 days
    for i in range(len(cafe_means)):
        for days in range(100):
            totalHap += random.normalvariate(cafe_means[i], cafe_devs[i])
            # adds to total hap variable
    return totalHap
#finds sum of means and multiplies by 100


#Tamar Shuster
#Go to cafeterias for
#   3 days, find the
#   the happiest cafeteria level and go
#   there for the rest of the 297 days
def exploitOnly():
    totalHap = 0
    bestCafe = 0
    haps = []
    #looks at the first 3 days and records highest hap level
    for cafe in range(3):
        randomHap = random.normalvariate(cafe_means[cafe], cafe_devs[cafe])
        #makes a list to iterate to find bestHap Level
        haps.append(randomHap)
        #adds to total hap variable
        totalHap += randomHap
    #finds happiest Cafe index
    bestCafe = haps.index(max(haps))
    #goes to happiest Cafe index for the 297 days left
    for days in range(3, num_days):
        randomHapforBestCafe = random.normalvariate(cafe_means[bestCafe], cafe_devs[bestCafe])
        #adds to total hap variable
        totalHap = totalHap + randomHapforBestCafe
    return totalHap


# Stella Levy
# eGreedy
# goes to each cafeteria once
#goes to a random cafeteria e% of the time
#goes to best cafeteria 100 - e% of the time
def eGreedy(e=10):

    # lists mean & standard deviation (sd) for each cafeteria
    c1 = [cafe_means[0], cafe_devs[0]]
    c2 = [cafe_means[1], cafe_devs[1]]
    c3 = [cafe_means[2], cafe_devs[2]]
    # lists cafeterias together
    cafes = [c1, c2, c3]

    # creates empty lists for happiness values
    c1vals = []
    c2vals = []
    c3vals = []
    # lists happiness values together
    happy_vals = [c1vals, c2vals, c3vals]

    # starts with 300 days
    days_left = 300

    # generates one happiness value from each 
    # cafeteria over the first three days
    for index, cafe in enumerate(cafes):
        happy_vals[index].append(random.normalvariate(cafe[0], cafe[1]))
        days_left -= 1

    # each cafeteria now has one happiness value

    # sets each cafeteria's initial happiness 
    # average to its one generated value
    c1_average = c1vals[0]
    c2_average = c2vals[0]
    c3_average = c3vals[0]
    # lists averages together
    cafe_aves = [c1_average, c2_average, c3_average]

    while days_left:
        # generates r to decide whether to explore or exploit
        r = random.random()

        # if r < e, a random cafeteria is chosen (explore)
        if r < (e/100):
            ind = random.randint(0, 2)

        # if r >= e, the cafeteria with the highest 
        # happiness average is chosen (exploit)
        else:
            ind = cafe_aves.index(max(cafe_aves))

        # generates a happiness from value from 
        # the correct cafeteria
        happy_vals[ind].append(random.normalvariate(cafes[ind][0], cafes[ind][1]))
        days_left -= 1

        # re-calculates happiness averages
        for index, item in enumerate(cafe_aves):
            cafe_aves[index] = sum(happy_vals[index]) / len(happy_vals[index])

    total_happiness = sum(c1vals) + sum(c2vals) + sum(c3vals)
    return total_happiness


# Matilda Leighton
# Code uses variables to simulate different methods
# of attending cafes and display happiness 
# and regret results

# function that runs each method t number 
# of times and prints the
# expected happiness, expected regret, 
# simulated happiness,
# and simulated regret for each method
def simulation(t, e=10):
    # opptimum happiness
    optH = max(cafe_means) * 300 #best mean * num days
    # calculations of expected happiness and 
    # expected regret for each method
    expExploreH = 100 * (cafe_means[0] + cafe_means[1] + cafe_means[2])
    expExploreR = optH - expExploreH

    expExploitH = (cafe_means[0] + cafe_means[1] +
                   cafe_means[2] + (max(cafe_means) * 297))
    expExploitR = optH - expExploitH

    expEGH = ((((100 - e)/100)*300) * max(cafe_means) + ((e/100)*300) *
              ((1/3)*cafe_means[0] + (1/3)*cafe_means[1] + (1/3)*cafe_means[2]))
    expEGR = optH - expEGH

    # empty lists to store happiness values from each time
    # each method is run
    explore_values = []
    exploit_values = []
    greedy_values = []

    # t number of times, get the happiness from 
    # each method by calling
    # the function and adding it to the 
    # corresponding list of values
    for i in range(t):
        hap = exploreOnly()
        explore_values.append(hap)
        hap = exploitOnly()
        exploit_values.append(hap)
        hap = eGreedy()
        greedy_values.append(hap)

    # calculate the average happiness for 
    # each method based
    # off of the values stored in the 
    # corresponding lists
    avg_explore = sum(explore_values) / t
    avg_exploit = sum(exploit_values) / t
    avg_greedy = sum(greedy_values) / t

    # calculate regret
    explore_regret = optH - avg_explore
    exploit_regret = optH - avg_exploit
    greedy_regret = optH - avg_greedy

    # print results in given format
    print("Optimum Happiness: %.2f\n" %optH)

    print("Explore Only:")
    print("Expected Happiness: %.2f" %expExploreH)
    print("Expected Regret: %.2f" %expExploreR)
    print("Simulated Happiness: %.2f" %avg_explore)
    print("Simulated Regret: %.2f\n" %explore_regret)

    print("Exploit Only:")
    print("Expected Happiness: %.2f" %expExploitH)
    print("Expected Regret: %.2f" %expExploitR)
    print("Simulated Happiness: %.2f" %avg_exploit)
    print("Simulated Regret: %.2f\n" %exploit_regret)

    print("eGreedy:")
    print("Expected Happiness: %.2f" %expEGH)
    print("Expected Regret: %.2f" %expEGR)
    print("Simulated Happiness: %.2f" %avg_greedy)
    print("Simulated Regret: %.2f\n" %greedy_regret)


simulation(10000)
