
from typing import final
from dataclasses import dataclass
from math import sin, cos, radians, atan2, sqrt
from common import Problem, Node, build_path
from best_first import best_first_search

@dataclass(frozen=True)
class LatLon:
    lat: float
    lon: float

@dataclass(frozen=True)
class City: 
    name: str
    pos: LatLon

    def __repr__(self) -> str:
        return f"City({self.name})"

    __str__ = __repr__

@dataclass(frozen=True)
class Road:
    end: City
    length: float

    def __repr__(self) -> str:
        return f"Road({self.length})"

    __str__ = __repr__


def angular_distance(p1: LatLon, p2: LatLon) -> float:

    lat1, lon1 = radians(p1.lat), radians(p1.lon)
    lat2, lon2 = radians(p2.lat), radians(p2.lon)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    # Haversine formula
    a = sin(dlat / 2)**2 + cos(lat1) * cos(lat2) * sin(dlon / 2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return c


EARTHS_RADIUS = 3959.0  # miles

@final
class TouristInRomania:

    O  = City("Oradea",         LatLon(47.043756487702645, 21.92725166284484))
    Z  = City("Zernid",         LatLon(46.62205850176225, 21.51785490389539))
    A  = City("Arad",           LatLon(46.18450635347687, 21.355309418971448))
    T  = City("Timisoara",      LatLon(45.75233383530664, 21.232844665673202))

    L  = City("Lugoj",          LatLon(45.70726659329416, 21.975170612793484))
    M  = City("Mehadia",        LatLon(44.90332922515981, 22.368958245766894))
    D  = City("Drobeta",        LatLon(44.63659023267608, 22.652403335653606))

    S  = City("Sibiu",          LatLon(45.79517278532451, 24.174441198248804))
    RV = City("Rimnicu Vilcea", LatLon(45.10377284088731, 24.368297643279202))
    C  = City("Craiva",         LatLon(44.32630795313311, 23.77962124891943))

    F  = City("Fagaras",        LatLon(45.840432467023795, 24.949139816418484))
    P  = City("Piesti",         LatLon(44.8539786763984, 24.87602087389108))

    B  = City("Bucharest",      LatLon(44.4356935060438, 26.130519000591406))
    G  = City("Giurgiu",        LatLon(43.904231636184385, 25.955043215806032))


    N  = City("Neamt",          LatLon(46.925181456810215, 26.426096796375187))
    I  = City("Iasi",           LatLon(47.164763015247395, 27.587581093912835))
    V  = City("Vaslui",         LatLon(46.64237753849117, 27.724446512778268))
    U  = City("Urzeni",         LatLon(44.72100023764811, 26.696372723357335))

    H  = City("Hirsova",        LatLon(44.68666160555501, 27.94960321775483))
    E  = City("Eforie",         LatLon(44.03102148580586, 28.62112164902922))

    cities = [O, Z, A, T, L, M, D, S, RV, C, F, P, B, G, N, I, V, U, H, E] 

    # distances in miles
    map = {
        O: {Road(Z, 71), Road(S, 151)},
        Z: {Road(O, 71,), Road(A, 75)},
        A: {Road(Z, 75), Road(S, 140), Road(T, 118)},
        T: {Road(A, 118), Road(L, 111)},

        L: {Road(T, 111), Road(M, 70)},
        M: {Road(M, 70), Road(D, 75)},
        D: {Road(M, 75), Road(C, 120)},

        S: {Road(O, 151), Road(A, 140), Road(F, 99), Road(RV, 80)},
        RV: {Road(S, 80), Road(C, 146), Road(P, 97)},
        C: {Road(D, 120), Road(RV, 146), Road(P, 138)},

        F: {Road(S, 99), Road(B, 211)},
        P: {Road(RV, 97), Road(C, 138), Road(B, 101)},

        B: {Road(P, 101), Road(F, 211), Road(G, 90), Road(B, 85)},
        G: {Road(B,90)},

        N: {Road(I, 87)},
        I: {Road(N, 87), Road(V, 92)},
        V: {Road(I, 92), Road(U, 142)},
        U: {Road(B, 85), Road(V, 142), Road(H, 98)},

        H: {Road(U, 98), Road(E, 86)},
        E: {Road(E, 86)},
    }

    @staticmethod
    def actions(city: City) -> set[Road]:
        return TouristInRomania.map[city]

    @staticmethod
    def action_cost(_: City, road: Road, __: City) -> float:
        return road.length

    @staticmethod
    def result(_: City, road: Road) -> City:
        return road.end

    def g(self, n: Node[City, Road]) -> float:
        return n.path_cost
    
    def h(self, n: Node[City, Road]) -> float:
        return EARTHS_RADIUS*angular_distance(n.state.pos, self.end.pos)

    def __init__(self, start: City, end: City):
        if start not in TouristInRomania.cities:
            raise ValueError(f"{start} is not part of TouristInRomania.cities")
        if end not in TouristInRomania.cities:
            raise ValueError(f"{end} is not part of TouristInRomania.cities")

        self.end = end
        self.problem = Problem(
            start,
            lambda city: city == end,
            TouristInRomania.actions,
            TouristInRomania.action_cost,
            TouristInRomania.result
        )

    def breadth_first_search(self) -> list[City | Road]:
        sol = best_first_search(self.problem, lambda _: 1)
        return build_path(sol)

    def uniform_cost_search(self) -> list[City | Road]:
        sol = best_first_search(self.problem, lambda n: self.g(n))
        return build_path(sol)

    def greedy_best_first_search(self) -> list[City | Road]:
        sol = best_first_search(self.problem, lambda n: self.h(n))
        return build_path(sol)

    def a_star_search(self) -> list[City | Road]:
        sol = best_first_search(self.problem, lambda n: self.g(n) + self.h(n))
        return build_path(sol)
