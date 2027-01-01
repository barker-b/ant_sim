class Settings:
    def __init__(self):
        # Ant settings
        self.ant_speed = 0.75
        self.spawn_delay = 5000
        self.initial_move = 500
        self.moves = [70, 100, 130, 160]
        self.vectors = [
            (0, -1),
            (1, -1),
            (1, 0),
            (1, 1),
            (0, 1),
            (-1, 1),
            (-1, 0),
            (-1, -1)
        ]

        #  Counters
        self.total_ants = 0
        self.gathering_ants = 0
        self.wandering_ants = 0

        # Time
        self.start_time = 0
        self.current_time = 0
        self.elapsed_time = 0
        self.spawn_timer = 0

        # Food
        self.resources = 100

        # Hill
        self.hill_resources = 0