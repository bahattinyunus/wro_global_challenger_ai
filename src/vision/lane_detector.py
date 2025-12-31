import cv2
import numpy as np
import logging

class LaneDetector:
    def __init__(self, config):
        self.config = config
        self.roi_ratio = config.get("vision.lane_detection.roi_height_ratio", 0.5)
        self.last_steering_angle = 0
        logging.info("LaneDetector başlatıldı.")

    def process(self, frame):
        """
        Şerit tespiti ve direksiyon açısı hesabı yapar.
        :param frame: Kameradan gelen ham görüntü
        :return: (işlenmiş_görüntü, açı)
        """
        h, w = frame.shape[:2]
        
        # Region of Interest (ROI) kesme
        roi_start_h = int(h * self.roi_ratio)
        roi = frame[roi_start_h:h, 0:w]
        
        # Ön işleme
        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (5, 5), 0)
        
        # Kenar tespiti (Canny) - Parametreler dinamik olabilir
        edges = cv2.Canny(blur, 50, 150)
        
        # Basit açı hesabı (Mock - Geliştirilebilir)
        # Beyaz piksellerin ağırlık merkezi hesaplanabilir
        M = cv2.moments(edges)
        if M["m00"] != 0:
            cx = int(M["m10"] / M["m00"])
            # Görüntü merkezine göre sapma
            center_offset = cx - (w // 2)
            # Açıya dönüştür (basit orantı)
            steering_angle = np.clip(center_offset / (w/2) * 45, -45, 45)
            self.last_steering_angle = steering_angle
        else:
            steering_angle = self.last_steering_angle

        return edges, steering_angle
