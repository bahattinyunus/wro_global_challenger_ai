import cv2
import time
import argparse
import logging

# Modüler İçe Aktarımlar
from src.core.config_manager import ConfigManager
from src.core.event_bus import EventBus
from src.utils import setup_logger
from src.vision.lane_detector import LaneDetector
from src.vision.object_rec import ObjectRecognizer
from src.control.motion_planner import MotionPlanner

def main():
    """
    World Robot Olympiad (WRO) Global Challenger AI
    Otonom Navigasyon ve Görüntü İşleme Ana Döngüsü
    """
    
    # Argümanları ayrıştır
    parser = argparse.ArgumentParser(description="WRO Global Challenger AI Robot Controller")
    parser.add_argument("--mode", type=str, default="autonomous", help="Çalışma modu: autonomous | manual | calibration")
    parser.add_argument("--debug", action="store_true", help="Debug görüntülerini pencerede göster")
    args = parser.parse_args()

    # Temel Sistem Başlatma
    logger = setup_logger()
    config = ConfigManager() # Singleton
    event_bus = EventBus()   # Singleton
    
    logger.info(f"Sistem başlatılıyor... Mod: {args.mode}")
    logger.info(f"Uygulama Sürümü: {config.get('app.version')}")
    
    # Alt Modüllerin Kurulumu
    lane_detector = LaneDetector(config)
    object_recognizer = ObjectRecognizer(config)
    motion_planner = MotionPlanner(config)
    
    # Kamera başlat
    cam_index = config.get("vision.camera_index", 0)
    cap = cv2.VideoCapture(cam_index)
    
    if not cap.isOpened():
        logger.error(f"Kamera ({cam_index}) başlatılamadı!")
        return

    try:
        while True:
            cycle_start = time.time()
            
            ret, frame = cap.read()
            if not ret:
                logger.warning("Kare (frame) alınamadı.")
                break
            
            # --- 1. Algı (Perception) ---
            edges, steering_angle = lane_detector.process(frame)
            obstacles = object_recognizer.detect(frame)
            
            # --- 2. Planlama (Planning) ---
            left_motor, right_motor = motion_planner.plan(steering_angle, obstacles)
            
            # --- 3. Kontrol (Control) ---
            if args.mode == "autonomous":
                # Seri port veya motor sürücüye yazma işlemi burada yapılacak
                # drive_motors(left_motor, right_motor)
                pass
            
            # Debug Görüntüleme
            if args.debug:
                # Orijinal görüntü üzerine yazı yazma
                cv2.putText(frame, f"Angle: {steering_angle:.2f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                cv2.putText(frame, f"L: {left_motor} R: {right_motor}", (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
                
                cv2.imshow("WRO AI - Main", frame)
                cv2.imshow("WRO AI - Edges", edges)
                
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
                    
            # Döngü sürekliliğini sağla
            # time.sleep(0.001)
            
    except KeyboardInterrupt:
        logger.info("Kullanıcı tarafından durduruldu.")
    except Exception as e:
        logger.exception(f"Beklenmeyen Hata: {e}")
    finally:
        cap.release()
        cv2.destroyAllWindows()
        logger.info("Sistem kapatıldı.")

if __name__ == "__main__":
    main()
