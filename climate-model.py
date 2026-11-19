import numpy as np
sigma = 5.67 * (10 ** (-8)) #boltzmann constant
sol_const = 1370 # solar constant

class Earth:
    def __init__(self, surface: Surface, atmosphere: Atmosphere):
        self._albedo = surface.get_albedo()
        self._rad_frac = atmosphere.rad_frac(426)

    def mean_temp(self):
        T_0 = ((sol_const * (1-self._albedo))/(4 * sigma * (1- self._rad_frac/2))) ** 0.25
        return T_0

class Surface:
    def __init__(self):
        self._albedo = 0.3
    
    def get_albedo(self):
        return self._albedo

class Atmosphere:
    def __init__(self):
        self._rad_frac_0 = 0.754 #pre-industrial rad_frac based on albedo = 0.3. WHEN WE ADD ALBEDO FUNCTION THIS MUST BE CHANGED!!!!!!!!!
        self._temp_0 = 287 # pre-industrial Temp
        self._conc_CO_2_0 = 280 #pre-industiral CO_2

    def rad_frac(self, conc_CO_2):
        rad_frac = self._rad_frac_0 + (2 * 5.35 * np.log(conc_CO_2 / self._conc_CO_2_0))/(sigma * (self._temp_0 ** 4))
        return rad_frac

A = Atmosphere()
S = Surface()
E = Earth(S, A)

print(E.mean_temp())


        




