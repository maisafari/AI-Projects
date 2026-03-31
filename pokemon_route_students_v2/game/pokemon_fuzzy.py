import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl


def calculate_prob(level_input, effect_input):
    # -------- Variáveis --------
    level = ctrl.Antecedent(np.arange(-6, 7, 1), 'level')
    effect = ctrl.Antecedent(np.arange(0, 2.1, 0.1), 'effect')
    probability = ctrl.Consequent(np.arange(0, 1.1, 0.1), 'probability')

    # -------- Funções de pertença --------

    # Diferença de níveis
    level['low'] = fuzz.trimf(level.universe, [-6, -6, 0])
    level['equal'] = fuzz.trimf(level.universe, [-2, 0, 2])
    level['high'] = fuzz.trimf(level.universe, [0, 6, 6])

    # Efeito do ataque
    effect['weak'] = fuzz.trimf(effect.universe, [0, 0, 1])
    effect['normal'] = fuzz.trimf(effect.universe, [0.5, 1, 1.5])
    effect['strong'] = fuzz.trimf(effect.universe, [1, 2, 2])

    # Probabilidade de ganhar
    probability['low'] = fuzz.trimf(probability.universe, [0, 0, 0.5])
    probability['medium'] = fuzz.trimf(probability.universe, [0.25, 0.5, 0.75])
    probability['high'] = fuzz.trimf(probability.universe, [0.5, 1, 1])

    # -------- Regras --------

    rule1 = ctrl.Rule(level['low'] & effect['weak'], probability['low'])
    rule2 = ctrl.Rule(level['low'] & effect['normal'], probability['low'])
    rule3 = ctrl.Rule(level['low'] & effect['strong'], probability['medium'])

    rule4 = ctrl.Rule(level['equal'] & effect['weak'], probability['low'])
    rule5 = ctrl.Rule(level['equal'] & effect['normal'], probability['medium'])
    rule6 = ctrl.Rule(level['equal'] & effect['strong'], probability['high'])

    rule7 = ctrl.Rule(level['high'] & effect['weak'], probability['medium'])
    rule8 = ctrl.Rule(level['high'] & effect['normal'], probability['high'])
    rule9 = ctrl.Rule(level['high'] & effect['strong'], probability['high'])

    # -------- Sistema --------
    fuzzy_ctrl = ctrl.ControlSystem([
        rule1, rule2, rule3,
        rule4, rule5, rule6,
        rule7, rule8, rule9
    ])

    fuzzy_game = ctrl.ControlSystemSimulation(fuzzy_ctrl)

    # -------- Garantir limites --------
    if level_input < -6:
        level_input = -6
    elif level_input > 6:
        level_input = 6

    if effect_input < 0:
        effect_input = 0
    elif effect_input > 2:
        effect_input = 2

    # -------- Inputs --------
    fuzzy_game.input['level'] = level_input
    fuzzy_game.input['effect'] = effect_input

    # -------- Computar --------
    fuzzy_game.compute()

    return fuzzy_game.output['probability']
