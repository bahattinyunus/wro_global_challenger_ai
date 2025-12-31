class PIDController:
    def __init__(self, kp, ki, kd):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        
        self.prev_error = 0
        self.integral = 0

    def update(self, error, dt):
        """
        PID döngüsü hesabı.
        :param error: Hedef değer ile mevcut değer arasındaki fark (Hata)
        :param dt: Geçen süre (delta time)
        :return: Kontrol çıktısı (örn: motor gücü düzeltmesi)
        """
        self.integral += error * dt
        derivative = (error - self.prev_error) / dt if dt > 0 else 0
        
        output = (self.kp * error) + (self.ki * self.integral) + (self.kd * derivative)
        
        self.prev_error = error
        return output
