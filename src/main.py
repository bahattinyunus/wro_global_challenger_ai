import cv2
import time
import argparse
from utils import load_config, setup_logger, process_frame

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

    # Konfigürasyon ve Logları yükle
    config = load_config()
    logger = setup_logger()
    
    logger.info(f"Sistem başlatılıyor... Mod: {args.mode}")
    
    # Kamera başlat (Index 0 genelde varsayılan webcam'dir)
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        logger.error("Kamera başlatılamadı!")
        return

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                logger.warning("Kare (frame) alınamadı, kamera bağlantısını kontrol edin.")
                break
            
            # Görüntü İşleme
            processed_data = process_frame(frame, debug=args.debug)
            
            # Robot Kontrol Mantığı (Basit Örnek)
            if args.mode == "autonomous":
                # processed_data'ya göre motorlara komut gönder
                pass
            
            # Debug görüntüsü
            if args.debug:
                cv2.imshow("WRO AI Vision", frame)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
                    
            # Ana döngü hızı kontrolü
            time.sleep(0.01)
            
    except KeyboardInterrupt:
        logger.info("Kullanıcı tarafından durduruldu.")
    finally:
        cap.release()
        cv2.destroyAllWindows()
        logger.info("Sistem kapatıldı.")

if __name__ == "__main__":
    main()
