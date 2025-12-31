import cv2
import numpy as np
import logging

class ObjectRecognizer:
    def __init__(self, config):
        self.config = config
        self.red_limits = config.get("vision.object_detection.red")
        self.green_limits = config.get("vision.object_detection.green")
        logging.info("ObjectRecognizer başlatıldı (HSV Color Based).")

    def detect(self, frame):
        """
        Renk tabanlı nesne tespiti yapar.
        :param frame: Giriş görüntüsü
        :return: Tespit edilen nesnelerin listesi
        """
        detections = []
        
        # Gürültü azaltma
        blur = cv2.GaussianBlur(frame, (11, 11), 0)
        hsv = cv2.cvtColor(blur, cv2.COLOR_BGR2HSV)
        
        # Kırmızı ve Yeşil için tarama
        colors = {"red": self.red_limits, "green": self.green_limits}
        
        for color_name, limits in colors.items():
            if not limits: continue
            
            lower = np.array(limits["lower"])
            upper = np.array(limits["upper"])
            min_area = limits.get("min_area", 500)
            
            mask = cv2.inRange(hsv, lower, upper)
            
            # Morfolojik işlemler (Erosion + Dilation = Opening) - Gürültü temizleme
            mask = cv2.erode(mask, None, iterations=2)
            mask = cv2.dilate(mask, None, iterations=2)
            
            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            for ptr in contours:
                area = cv2.contourArea(ptr)
                if area > min_area:
                    x, y, w, h = cv2.boundingRect(ptr)
                    detections.append({
                        "class": color_name,
                        "bbox": [x, y, w, h],
                        "area": area
                    })
                    
                    # Debug için dikdörtgen çiz (isteğe bağlı, main.py'de de yapılabilir ama burası daha temiz)
                    # cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 2)
        
        return detections
