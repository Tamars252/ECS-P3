
# Matilda Leighton
# Code uses variables to simulate different methods
# of attending cafes and display happiness and regret results

# variables for cafe mean happiness and standard deviation
cafe_means = [7, 4, 10]
cafe_devs = [3, 10, 6]

# optimum happiness
# calculated by multiplying the max possible happiness by the total number of days
optH = max(cafe_means)*300

# Dummy functions
def exploreOnly():
    return 1
def exploitOnly():
    return 2
def eGreedy(e=10):
    return e

# function that runs each method t number of times and prints the
# expected happiness, expected regret, simulated happiness,
# and simulated regret for each method
def simulation(t, e=10):

    # calculations of expected happiness and expected regret for each method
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

    # t number of times, get the happiness from each method by calling
    # the function and adding it to the corresponding list of values
    for i in range(t):
        hap = exploreOnly()
        explore_values.append(hap)
        hap = exploitOnly()
        exploit_values.append(hap)
        hap = eGreedy()
        greedy_values.append(hap)

    # calculate the average happiness for each method based
    # off of the values stored in the corresponding lists
    avg_explore = sum(explore_values) / t
    avg_exploit = sum(exploit_values) / t
    avg_greedy = sum(greedy_values) / t

    # calculate regret
    explore_regret = optH - avg_explore
    exploit_regret = optH - avg_exploit
    greedy_regret = optH - avg_greedy

    # print results in given format
    print(f"Optimum Happiness: {optH} \n")

    print("Explore Only:")
    print(f"Expected Happiness: {round(expExploreH, 2)}")
    print(f"Expected Regret: {round(expExploreR, 2)}")
    print(f"Simulated Happiness: {round(avg_explore, 2)}")
    print(f"Simulated Regret: {round(explore_regret, 2)} \n")

    print("Exploit Only:")
    print(f"Expected Happiness: {round(expExploitH, 2)}")
    print(f"Expected Regret: {round(expExploitR, 2)}")
    print(f"Simulated Happiness: {round(avg_exploit, 2)}")
    print(f"Simulated Regret: {round(exploit_regret, 2)} \n")

    print("eGreedy:")
    print(f"Expected Happiness: {round(expEGH, 2)}")
    print(f"Expected Regret: {round(expEGR, 2)}")
    print(f"Simulated Happiness: {round(avg_greedy, 2)}")
    print(f"Simulated Regret: {round(greedy_regret, 2)} \n")


simulation(10000)
