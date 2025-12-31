import logging

class EventBus:
    """
    Modüller arası gevşek bağlı (loose coupled) iletişim için Olay Yöneticisi.
    Singleton Pattern kullanır.
    """
    _instance = None
    _subscribers = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(EventBus, cls).__new__(cls)
        return cls._instance

    def subscribe(self, event_type, callback):
        if event_type not in self._subscribers:
            self._subscribers[event_type] = []
        self._subscribers[event_type].append(callback)
        logging.debug(f"EventBus: '{event_type}' için yeni abone eklendi.")

    def publish(self, event_type, data=None):
        if event_type in self._subscribers:
            for callback in self._subscribers[event_type]:
                try:
                    callback(data)
                except Exception as e:
                    logging.error(f"EventBus: '{event_type}' callback hatası: {e}")
