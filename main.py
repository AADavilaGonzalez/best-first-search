from tourist_in_romania import TouristInRomania as TIR

path = TIR(TIR.A, TIR.B).breadth_first_search()
print(path)

path = TIR(TIR.B, TIR.C).uniform_cost_search()
print(path)

path = TIR(TIR.C, TIR.D).greedy_best_first_search()
print(path)

path = TIR(TIR.D, TIR.E).a_star_search()
print(path)
