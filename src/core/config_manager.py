import json
import os
import logging

class ConfigManager:
    _instance = None
    _config = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ConfigManager, cls).__new__(cls)
            cls._instance._load_config()
        return cls._instance

    def _load_config(self):
        config_path = os.path.join(os.getcwd(), 'config', 'settings.json')
        try:
            with open(config_path, 'r') as f:
                self._config = json.load(f)
            logging.info("Konfigürasyon başarıyla yüklendi.")
        except Exception as e:
            logging.error(f"Konfigürasyon dosyası yüklenemedi: {e}")
            # Fallback (varsayılan) değerler
            self._config = {"app": {"debug_mode": True}}

    def get(self, key, default=None):
        """
        Nokta notasyonu ile konfigürasyon değerine erişim sağlar.
        Örn: get("vision.camera_index")
        """
        keys = key.split('.')
        value = self._config
        try:
            for k in keys:
                value = value[k]
            return value
        except KeyError:
            return default
