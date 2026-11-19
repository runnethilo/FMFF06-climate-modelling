import numpy as np

class Earth:
    def __init__(self, albedo: float, radiation_frac: float):
        self._albedo = albedo
        self._rad_frac = radiation_frac
        self._sol_const = 1370
        self._sigma = 5.67 * (10 ** (-8))

    def mean_temp(self):
        T_0 = ((self._sol_const * (1-self._albedo))/(4 * self._sigma * (1- self._rad_frac/2))) ** 0.25
        return T_0

class Albedo:
    def __init__(self):
        pass

class Atmosphere:
    def __init__(self):
        self._rad_frac_0 = 0.754 #pre-industrial rad_frac based on albedo = 0.3. WHEN WE ADD ALBEDO FUNCTION THIS MUST BE CHANGED!!!!!!!!!
        self._temp_0 = 287 # pre-industrial Temp
        self._conc_CO_2_0 = 280 #pre-industiral CO_2
        self._sigma = 5.67 * (10 ** (-8)) #boltzmann constant


    def rad_frac(self, conc_CO_2):
        rad_frac = self._rad_frac_0 + (2 * 5.35 * np.log(conc_CO_2 / self._conc_CO_2_0))/(self._sigma * (self._temp_0 ** 4))
        return rad_frac

A = Atmosphere()
f = A.rad_frac(426)

E = Earth(0.3, f)

print(E.mean_temp())


        




