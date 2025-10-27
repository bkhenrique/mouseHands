"""
Mouse Hands - Controle o mouse com suas mãos
Multiplataforma: Windows, Mac, Linux
"""

import cv2
import sys
import traceback
from hand_tracker import HandTracker
from gesture_recognizer import GestureRecognizer
from mouse_controller import MouseController
from calibration import CameraCalibration
import config


def main():
    print("=" * 60)
    print("MOUSE HANDS - Controle de Mouse por Gestos")
    print("=" * 60)
    print()
    print("Iniciando sistema...")
    print()
    print("Controles:")
    print("  - Mova o dedo indicador para mover o mouse")
    print("  - Aproxime polegar e indicador (pinça) para clicar")
    print("  - Pressione 'c' para calibrar câmera")
    print("  - Pressione 'q' para sair")
    print()
    print("Aguarde a câmera inicializar...")
    print()

    try:
        cap = cv2.VideoCapture(config.CAMERA_INDEX)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.CAMERA_WIDTH)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.CAMERA_HEIGHT)
        cap.set(cv2.CAP_PROP_FPS, config.CAMERA_FPS)

        if not cap.isOpened():
            print("ERRO: Não foi possível abrir a câmera")
            print()
            print("Soluções:")
            print("  1. Verifique se a câmera está conectada")
            print("  2. Tente alterar CAMERA_INDEX em config.py (0, 1, 2...)")
            print("  3. Verifique permissões de câmera no Mac:")
            print("     Sistema > Segurança e Privacidade > Câmera")
            print()
            return

        print("Inicializando rastreador de mãos...")
        tracker = HandTracker()

        print("Inicializando reconhecedor de gestos...")
        gesture = GestureRecognizer()

        print("Inicializando controlador de mouse...")
        mouse = MouseController()

        print("Inicializando calibração...")
        calibration = CameraCalibration()

        if config.USE_CALIBRATION:
            if not calibration.load_calibration():
                print()
                print("Nenhuma calibração encontrada.")
                print("Pressione 'c' durante a execução para calibrar.")

        print()
        print("=" * 60)
        print("Sistema iniciado com sucesso!")
        print("Use suas mãos para controlar o mouse.")
        print("Pressione 'c' para calibrar | 'q' para sair")
        print("=" * 60)
        print()

        frame_count = 0

        while True:
            success, frame = cap.read()

            if not success:
                print("Erro ao capturar frame da câmera")
                break

            frame_count += 1

            if frame_count % config.SKIP_FRAMES != 0:
                continue

            frame = cv2.flip(frame, 1)

            frame = tracker.find_hands(frame, draw=True)

            landmark_list = tracker.get_position(frame, hand_no=0)

            if len(landmark_list) > 0:
                index_pos = tracker.get_finger_position(landmark_list, config.INDEX_TIP)
                thumb_pos = tracker.get_finger_position(landmark_list, config.THUMB_TIP)

                if index_pos:
                    x, y = index_pos

                    cv2.circle(frame, (x, y), 15, config.COLOR_GREEN, cv2.FILLED)

                    height, width, _ = frame.shape

                    if config.USE_CALIBRATION and calibration.calibration_data:
                        screen_x, screen_y = calibration.get_calibrated_position(x, y)
                    else:
                        screen_x, screen_y = mouse.map_coordinates(x, y, width, height)

                    mouse.move_mouse_direct(screen_x, screen_y)

                if gesture.detect_click(thumb_pos, index_pos):
                    if frame_count % 30 == 0:
                        print("Click detectado")
                    mouse.click()
                    if index_pos:
                        cv2.circle(frame, index_pos, 25, config.COLOR_RED, 3)

                gesture_state = gesture.get_gesture_state(thumb_pos, index_pos)
                cv2.putText(
                    frame,
                    f"Gesto: {gesture_state}",
                    (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    config.COLOR_YELLOW,
                    2
                )

            hand_count = tracker.get_hand_count()
            status = "Calibrado" if calibration.calibration_data else "Nao calibrado"
            cv2.putText(
                frame,
                f"Maos: {hand_count} | Status: {status}",
                (10, 70),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                config.COLOR_BLUE,
                2
            )

            cv2.putText(
                frame,
                "Pressione 'c' para calibrar | 'q' para sair",
                (10, 110),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                config.COLOR_BLUE,
                1
            )

            cv2.imshow("Mouse Hands", frame)

            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                print()
                print("Encerrando...")
                break
            elif key == ord('c'):
                print()
                print("Iniciando calibração...")
                cv2.destroyAllWindows()
                if calibration.run_calibration():
                    print("Calibração concluída!")
                else:
                    print("Calibração cancelada")
                cv2.namedWindow("Mouse Hands")
                print("Voltando ao modo normal...")

    except KeyboardInterrupt:
        print()
        print("Interrompido pelo usuario")
    except Exception as e:
        print()
        print(f"ERRO: {e}")
        print()
        print("Detalhes do erro:")
        import traceback
        traceback.print_exc()
    finally:
        print()
        print("Limpando recursos...")
        cap.release()
        cv2.destroyAllWindows()
        print("Sistema encerrado com sucesso!")
        print()


if __name__ == "__main__":
    main()

