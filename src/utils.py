import logging
import cv2
import numpy as np
import json
import os

def setup_logger():
    """Projeye özel logger konfigürasyonu."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - [%(levelname)s] - %(message)s',
        handlers=[
            logging.StreamHandler()
        ]
    )
    return logging.getLogger("WRO_AI")

def load_config(config_path="config.json"):
    """Konfigürasyon dosyasını yükler, yoksa varsayılanları döner."""
    default_config = {
        "camera_width": 640,
        "camera_height": 480,
        "motor_speed_base": 50,
        "steering_gain": 0.8
    }
    
    if not os.path.exists(config_path):
        return default_config
        
    try:
        with open(config_path, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Konfig yükleme hatası: {e}")
        return default_config

def process_frame(frame, debug=False):
    """
    Görüntü işleme pipeline'ı.
    - Şerit takibi için renk maskeleme
    - Nesne tespiti (Engel algılama)
    """
    # Örnek: Basit gri dönüşüm
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Buraya karmaşık algoritmalar eklenecek (Lane Detection, YOLO inference vb.)
    
    return {
        "steering_angle": 0,
        "obstacle_detected": False
    }
