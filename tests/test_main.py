import unittest
from src.core.config_manager import ConfigManager
from src.control.pid_controller import PIDController

class TestCoreSystem(unittest.TestCase):
    def test_config_manager_singleton(self):
        cfg1 = ConfigManager()
        cfg2 = ConfigManager()
        self.assertIs(cfg1, cfg2, "ConfigManager Singleton değil!")

    def test_pid_logic(self):
        pid = PIDController(kp=1.0, ki=0, kd=0)
        output = pid.update(error=10, dt=1)
        self.assertEqual(output, 10.0, "PID KP hesabı hatalı")

if __name__ == '__main__':
    unittest.main()
