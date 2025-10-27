"""
Script de diagnóstico para Mouse Hands
Verifica se tudo está configurado corretamente
"""

import sys
import os

print("=" * 60)
print("DIAGNÓSTICO - Mouse Hands")
print("=" * 60)
print()

print("1. Verificando Python...")
print(f"   Versão: {sys.version}")
print(f"   Executável: {sys.executable}")
print()

print("2. Testando importações...")
print()

# Teste OpenCV
try:
    import cv2
    print("   ✓ OpenCV importado com sucesso")
    print(f"     Versão: {cv2.__version__}")
except ImportError as e:
    print(f"   ✗ Erro ao importar OpenCV: {e}")
    print("     Execute: pip install opencv-python")
print()

# Teste MediaPipe
try:
    import mediapipe as mp
    print("   ✓ MediaPipe importado com sucesso")
except ImportError as e:
    print(f"   ✗ Erro ao importar MediaPipe: {e}")
    print("     Execute: pip install mediapipe")
print()

# Teste PyAutoGUI
try:
    import pyautogui
    print("   ✓ PyAutoGUI importado com sucesso")
except ImportError as e:
    print(f"   ✗ Erro ao importar PyAutoGUI: {e}")
    print("     Execute: pip install pyautogui")
print()

# Teste NumPy
try:
    import numpy as np
    print("   ✓ NumPy importado com sucesso")
    print(f"     Versão: {np.__version__}")
except ImportError as e:
    print(f"   ✗ Erro ao importar NumPy: {e}")
    print("     Execute: pip install numpy")
print()

print("3. Testando câmera...")
try:
    import cv2
    cap = cv2.VideoCapture(0)
    if cap.isOpened():
        print("   ✓ Câmera detectada e funcionando")
        ret, frame = cap.read()
        if ret:
            print(f"     Resolução: {frame.shape[1]}x{frame.shape[0]}")
        cap.release()
    else:
        print("   ✗ Câmera não pode ser aberta")
        print("     Verifique se a câmera está conectada")
        print("     Ou tente alterar CAMERA_INDEX em config.py")
except Exception as e:
    print(f"   ✗ Erro ao testar câmera: {e}")
print()

print("4. Testando módulos locais...")
try:
    import config
    print("   ✓ config.py importado com sucesso")
except Exception as e:
    print(f"   ✗ Erro ao importar config.py: {e}")
print()

try:
    import hand_tracker
    print("   ✓ hand_tracker.py importado com sucesso")
except Exception as e:
    print(f"   ✗ Erro ao importar hand_tracker.py: {e}")
print()

try:
    import gesture_recognizer
    print("   ✓ gesture_recognizer.py importado com sucesso")
except Exception as e:
    print(f"   ✗ Erro ao importar gesture_recognizer.py: {e}")
print()

try:
    import mouse_controller
    print("   ✓ mouse_controller.py importado com sucesso")
except Exception as e:
    print(f"   ✗ Erro ao importar mouse_controller.py: {e}")
print()

print("=" * 60)
print("Diagnóstico concluído!")
print("=" * 60)
print()
print("Se todos os testes passaram, execute: python3 main.py")
print()

