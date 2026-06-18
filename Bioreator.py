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

import numpy as np
def Vmax_Arrhenius(T,params):
  Vmaxref = params.Vmaxref
  Tref = params.Tref
  R = params.R
  Ea = params.Ea
  Vmax = Vmaxref*np.exp((-Ea/R)*((1/T)-(1/Tref)))
  return Vmax
  """
  S = Concentração do Substrato (mg/L)
  Vmax = Velocidade Máxima de Consumo (mg/L*h)
  Vmaxref = Velocidade Máxima de Consumo de Referência (mg/L*h)
  Km = Constante d Michaelis-Menten (mg/L
  T = Temperatura (K)
  Ea = Energia de Ativação (J/mol)
  Tref = Temperatura de Referencia (K)
  R = Constante dos Gases (J/mol*K)

  Essa Função e quem Calcula a velocidade Maxima de Arhenius para o Bioreator dependendo da Temperatura
  """           
def modelo_Bioreator(t,S,params):
  T=params.T
  dsdt = -Vmax_Arrhenius(T,params)*(S/(params.Km+S))
  return dsdt
  """
  S = Concentração do Substrato (mg/L)
  Vmax = Velocidade Máxima de Consumo (mg/L*h)
  Vmaxref = Velocidade Máxima de Consumo de Referência (mg/L*h)
  Km = Constante d Michaelis-Menten (mg/L
  T = Temperatura (K)
  Ea = Energia de Ativação (J/mol)
  Tref = Temperatura de Referencia (K)
  R = Constante dos Gases (J/mol*K)

  Essa função Modelo Bioreator Calcula A Variação da Concentração de Substrato no tempo
  """
import numpy as np
from scipy.integrate import solve_ivp
def simula_Bioreator(tempo,params):
  t_span = [0,tempo]
  cond_inicial = [params.S]
  t_eval = np.linspace(0,tempo,100)
  sol = solve_ivp(modelo_Bioreator, t_span, cond_inicial, t_eval=t_eval, args=(params,))
  return sol.t, sol.y[0]
  """
  S = Concentração do Substrato (mg/L)
  Vmax = Velocidade Máxima de Consumo (mg/L*h)
  Vmaxref = Velocidade Máxima de Consumo de Referência (mg/L*h)
  Km = Constante d Michaelis-Menten (mg/L
  T = Temperatura (K)
  Ea = Energia de Ativação (J/mol)
  Tref = Temperatura de Referencia (K)
  R = Constante dos Gases (J/mol*K)

  Essa função Simula Bioreator Calcula A Variação da Concentração de Substrato no tempo usando o solve_ivp como metodo de resolução de uma Edo Numérica
  """
