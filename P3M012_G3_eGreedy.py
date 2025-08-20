# Stella Levy - P3M012_G3
# eGreedy individual code
import random

cafe_means = [7, 4, 10]
cafe_devs = [3, 10, 6]

# calculates optimum happiness
optH = 300*max(cafe_means)

expEGH = 0
expEGR = 0

def eGreedy(e=10):
    # calculates expected happiness
    global expEGH
    global expEGR
    for cm in cafe_means:
        expEGH += 300*(e/100)*(1/3)*cm
    expEGH += 300*((100-e)/100)*max(cafe_means)
    print(expEGH)
    # calculates expected regret
    expEGR = optH - expEGH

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

    # generates one happiness value from each cafeteria over the first three days
    for index, cafe in enumerate(cafes):
        happy_vals[index].append(random.normalvariate(cafe[0], cafe[1]))
        days_left -= 1

    # each cafeteria now has one happiness value

    # sets each cafeteria's initial happiness average to its one generated value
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

        # if r >= e, the cafeteria with the highest happiness average is chosen (exploit)
        else:
            ind = cafe_aves.index(max(cafe_aves))

        # generates a happiness from value from the correct cafeteria
        happy_vals[ind].append(random.normalvariate(cafes[ind][0], cafes[ind][1]))
        days_left -= 1

        # re-calculates happiness averages
        for index, item in enumerate(cafe_aves):
            cafe_aves[index] = sum(happy_vals[index]) / len(happy_vals[index])

    total_happiness = sum(c1vals) + sum(c2vals) + sum(c3vals)
    return total_happiness

eGreedy()