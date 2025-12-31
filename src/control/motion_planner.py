import logging

class MotionPlanner:
    def __init__(self, config):
        self.config = config
        self.base_speed = config.get("control.base_speed", 50)
        logging.info("MotionPlanner başlatıldı.")

    def plan(self, steering_angle, obstacles):
        """
        Sensör verilerine göre motor komutlarını hesaplar.
        :param steering_angle: Şerit takibinden gelen açı
        :param obstacles: Tespit edilen engeller listesi
        :return: (sol_motor_hızı, sağ_motor_hızı)
        """
        # Basit mantık: Dönüşlerde hız kesme
        speed_factor = max(0.5, 1.0 - (abs(steering_angle) / 45.0))
        current_speed = self.base_speed * speed_factor

        # Engel varsa dur (Örnek güvenlik mekanizması)
        if len(obstacles) > 0:
            logging.warning("Engel tespit edildi! Yavaşlanıyor/Duruluyor.")
            current_speed = 0

        # Diferansiyel sürüş hesabı (Differential Drive)
        # steering_angle > 0 -> sağa dön -> sol motor hızlı
        # steering_angle < 0 -> sola dön -> sağ motor hızlı
        
        turn_offset = steering_angle * 1.5 # Katsayı konfigüre edilebilir
        
        left_motor = current_speed + turn_offset
        right_motor = current_speed - turn_offset
        
        return int(left_motor), int(right_motor)
