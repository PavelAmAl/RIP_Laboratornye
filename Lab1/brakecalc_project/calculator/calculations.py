from .services import SERVICES

def calculate_braking_distance(speed_kmh, selected_services_ids):
    """
    Правильный расчет тормозного пути
    Формула: S = V² / (254 * (φ + f))
    где:
    S - тормозной путь (м)
    V - скорость (км/ч)
    φ - коэффициент сцепления шин с дорогой
    f - коэффициент сопротивления качению (примерно 0.01-0.03)
    """
    selected_services = [s for s in SERVICES if s['id'] in selected_services_ids]
    
    if not selected_services:
        return 0
    
    # Находим резину и дорожные условия отдельно
    tires = [s for s in selected_services if s['type'] == 'tire']
    conditions = [s for s in selected_services if s['type'] == 'condition']
    
    # Базовый коэффициент сцепления
    if tires and conditions:
        # Берем коэффициент резины и умножаем на коэффициент дороги
        tire_coef = tires[0]['friction_coef']  # берем первую выбранную резину
        condition_coef = conditions[0]['friction_coef']  # берем первое выбранное условие
        total_friction = tire_coef * condition_coef
    elif tires:
        total_friction = tires[0]['friction_coef'] * 0.7  # если нет условия - предполагаем сухую дорогу
    elif conditions:
        total_friction = conditions[0]['friction_coef'] * 0.6  # если нет резины - предполагаем летнюю
    else:
        total_friction = 0.5  # значение по умолчанию
    
    # Добавляем коэффициент сопротивления качению
    rolling_resistance = 0.02
    
    # Расчет тормозного пути
    braking_distance = (speed_kmh ** 2) / (254 * (total_friction + rolling_resistance))
    return round(braking_distance, 2)

# Текущая заявка с РАБОЧИМ расчетом
CURRENT_CALCULATION = {
    'id': 777,
    'speed_kmh': 100,
    'selected_services_ids': [1, 4],  # Летняя резина + Сухой асфальт
    'result_braking_distance': None
}

# Рассчитываем при инициализации
CURRENT_CALCULATION['result_braking_distance'] = calculate_braking_distance(
    CURRENT_CALCULATION['speed_kmh'],
    CURRENT_CALCULATION['selected_services_ids']
)