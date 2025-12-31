import logging
import cv2
import numpy as np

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

def draw_text(img, text, pos, color=(0, 255, 0)):
    """Görüntü üzerine okunaklı metin yazar."""
    cv2.putText(img, text, pos, cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
