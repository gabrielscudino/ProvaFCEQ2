from dataclasses import dataclass
from scipy.integrate import solve_ivp

@dataclass
class ParametrosBioreator:
  """
  S = Concentração do Substrato (mg/L)
  Vmax = Velocidade Máxima de Consumo (mg/L*h)
  Vmaxref = Velocidade Máxima de Consumo de Referência (mg/L*h)
  Km = Constante d Michaelis-Menten (mg/L
  T = Temperatura (K)
  Ea = Energia de Ativação (J/mol)
  Tref = Temperatura de Referencia (K)
  R = Constante dos Gases (J/mol*K)
  """
  T: float = 298.15
  Vmaxref = 5
  Tref: float = 298.15
  R: float = 8.314
  Ea: float= 30000
  S: float= 100
  Km: float= 20 
