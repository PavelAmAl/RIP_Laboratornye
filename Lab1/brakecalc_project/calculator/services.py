SERVICES = [
    # === ТИПЫ РЕЗИНЫ ===
    {
        'id': 1,
        'name': 'Летняя резина Michelin Primacy 4',
        'description': 'Высококачественная летняя резина с отличным сцеплением на сухой дороге.',
        'friction_coef': 0.8,
        'price': 12000,
        'image_url': 'http://localhost:9000/static/images/summer_tire.jpg',
        'type': 'tire'
    },
    {
        'id': 2,
        'name': 'Зимняя шипованная резина Nokian Hakkapeliitta 10',
        'description': 'Шипованная зимняя резина для уверенного движения по льду и снегу.',
        'friction_coef': 0.3,
        'price': 15000,
        'image_url': 'http://localhost:9000/static/images/winter_tire.jpg',
        'type': 'tire'
    },
    {
        'id': 3,
        'name': 'Всесезонная резина Bridgestone',
        'description': 'Универсальная резина для любого времени года. Компромиссное решение.',
        'friction_coef': 0.6,
        'price': 11000,
        'image_url': 'http://localhost:9000/static/images/allseason_tire.jpg',
        'type': 'tire'
    },
    
    # === ДОРОЖНЫЕ УСЛОВИЯ ===
    {
        'id': 4,
        'name': 'Сухой асфальт',
        'description': 'Идеальные условия: сухая погода, чистое дорожное покрытие.',
        'friction_coef': 1.0,  # множитель 1.0 - не уменьшает сцепление
        'price': 0,
        'image_url': 'http://localhost:9000/static/images/dry_road.jpg',
        'type': 'condition'
    },
    {
        'id': 5,
        'name': 'Мокрая дорога после дождя',
        'description': 'Условие: недавно прошел дождь, асфальт мокрый.',
        'friction_coef': 0.7,  # уменьшает сцепление на 30%
        'price': 0,
        'image_url': 'http://localhost:9000/static/images/wet_road.jpg',
        'type': 'condition'
    },
    {
        'id': 6,
        'name': 'Гололед на дороге',
        'description': 'Условие: температура около нуля, дорога покрыта тонким слоем льда.',
        'friction_coef': 0.2,  # уменьшает сцепление на 80%
        'price': 0,
        'image_url': 'http://localhost:9000/static/images/icy_road.jpg',
        'type': 'condition'
    }
]