import numpy as np
sigma = 5.67 * (10 ** (-8)) #stefan boltzmann constant
sol_const = 1370 # solar constant

class Earth:
    def __init__(self, surface: Surface, atmosphere: Atmosphere):
        self._albedo = surface.get_albedo()
        self._rad_frac = atmosphere.rad_frac()

    def mean_temp(self):
        T_0 = ((sol_const * (1-self._albedo))/(4 * sigma * (1- self._rad_frac/2))) ** 0.25
        return T_0

class Surface:
    def __init__(self):
        self._albedo = 0.3
    
    def get_albedo(self):
        return self._albedo

class Atmosphere:
    def __init__(self, conc_CO_2, conc_N_2O, conc_CH_4):
        self._conc_CO_2 = conc_CO_2
        self._conc_N_2O = conc_N_2O
        self._conc_CH_4 = conc_CH_4

        #beräknat
        self._rad_frac_0 = 0.754 #pre-industrial rad_frac based on albedo = 0.3 and temp = 287K. ¨
        #källa?
        self._temp_0 = 287 # pre-industrial Temp
        #Källa är 1750-året från historical_data_concentrations_GHG.csv
        self._conc_CO_2_0 = 278.3 #pre-industiral CO_2 (ppm)
        self._conc_N_2O_0 = 270.1 #pre-industrial N_2O (ppb)
        self._conc_CH_4_0 = 729.2 #pre-industrial CH_4 (ppb)
        # dessa värden kommer från källan som heter AGUpubs "Radiative forcing for CO2 Mehtan...""
        self._a_1 = -2.4 * 10 ** (-7)
        self._b_1 = 7.2 * 10 ** (-4)
        self._c_1 = -2.1 * 10 ** (-4)
        self._a_2 = -8.0 * 10 ** (-6)
        self._b_2 = 4.2 * 10 ** (-6)
        self._c_2 = -4.9 * 10 ** (-6)
        self._a_3 = -1.3 * 10 ** (-6)
        self._b_3 = -8.2 * 10 ** (-6)


    def rad_frac(self):
        # mean of current and pre-industrial concentration (the bars in the table)
        conc_CO_2_mean = (self._conc_CO_2 + self._conc_CO_2_0) / 2
        conc_N_2O_mean = (self._conc_N_2O + self._conc_N_2O_0) / 2
        conc_CH_4_mean = (self._conc_CH_4 + self._conc_CH_4_0) / 2

        #delta_F is the difference in radiative forcing
        
        delta_F_CO_2 = (self._a_1 * (self._conc_CO_2 - self._conc_CO_2_0) ** 2
                        + self._b_1 * np.abs(self._conc_CO_2 - self._conc_CO_2_0)
                        + self._c_1 * conc_N_2O_mean
                        + 5.36) * np.log(self._conc_CO_2 / self._conc_CO_2_0)
        #2 * 5.35 * np.log(self._conc_CO_2 / self._conc_CO_2_0)/(sigma * (self._temp_0 ** 4))

        delta_F_N_2O = (self._a_2 * conc_CO_2_mean
                        + self._b_2 * conc_N_2O_mean
                        + self._c_2 * conc_CH_4_mean
                        + 0.117) * (np.sqrt(self._conc_N_2O) - np.sqrt(self._conc_N_2O_0))

        delta_F_CH_4 = (self._a_3 * conc_CH_4_mean
                        + self._b_3 * conc_N_2O_mean
                        + 0.043) * (np.sqrt(self._conc_CH_4) - np.sqrt(self._conc_CH_4_0))

        #delta_f is the fractional difference

        delta_f = (2 * (delta_F_CO_2 + delta_F_CH_4 + delta_F_N_2O)) / (sigma * (self._temp_0 ** 4))

        rad_frac = self._rad_frac_0 + delta_f
        return rad_frac

A = Atmosphere(427, 339.1, 1948)
S = Surface()  
E = Earth(S, A)

print(E.mean_temp())


        




