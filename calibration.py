"""
Calibração de Câmera - Mapear posição da câmera para coordenadas da tela
"""

import cv2
import json
import os
import numpy as np
from hand_tracker import HandTracker
import config


class CameraCalibration:
    def __init__(self):
        self.calibration_file = "calibration_data.json"
        self.calibration_points = []
        self.screen_points = [
            (50, 50),                          # Canto superior esquerdo
            (config.SCREEN_WIDTH - 50, 50),    # Canto superior direito
            (50, config.SCREEN_HEIGHT - 50),   # Canto inferior esquerdo
            (config.SCREEN_WIDTH - 50, config.SCREEN_HEIGHT - 50)  # Canto inferior direito
        ]
        self.current_point_index = 0
        self.calibration_data = None
        
    def load_calibration(self):
        """Carrega dados de calibração salvos"""
        if os.path.exists(self.calibration_file):
            try:
                with open(self.calibration_file, 'r') as f:
                    self.calibration_data = json.load(f)
                print("Calibração carregada com sucesso!")
                return True
            except Exception as e:
                print(f"Erro ao carregar calibração: {e}")
                return False
        return False
    
    def save_calibration(self):
        """Salva dados de calibração"""
        try:
            data = {
                'camera_points': self.calibration_points,
                'screen_points': self.screen_points
            }
            with open(self.calibration_file, 'w') as f:
                json.dump(data, f, indent=2)
            print("Calibração salva com sucesso!")
            self.calibration_data = data
            return True
        except Exception as e:
            print(f"Erro ao salvar calibração: {e}")
            return False
    
    def run_calibration(self):
        """Executa o processo de calibração interativo"""
        print("\n" + "=" * 60)
        print("CALIBRAÇÃO DE CÂMERA")
        print("=" * 60)
        print("\nVocê vai calibrar a câmera tocando nos cantos da tela.")
        print("Aponte com o dedo indicador para cada ponto que aparecer.")
        print("\nPressione ESPAÇO quando estiver pronto para cada ponto.")
        print("Pressione 'q' para cancelar.\n")
        
        cap = cv2.VideoCapture(config.CAMERA_INDEX)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.CAMERA_WIDTH)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.CAMERA_HEIGHT)
        
        if not cap.isOpened():
            print("Erro: Não foi possível abrir a câmera")
            return False
        
        tracker = HandTracker()
        self.calibration_points = []
        self.current_point_index = 0
        
        print(f"Ponto 1/4: Canto superior esquerdo")
        
        while self.current_point_index < len(self.screen_points):
            success, frame = cap.read()
            if not success:
                break
            
            frame = cv2.flip(frame, 1)
            frame = tracker.find_hands(frame, draw=True)
            
            # Desenhar ponto de calibração
            screen_point = self.screen_points[self.current_point_index]
            cv2.circle(frame, screen_point, 30, config.COLOR_GREEN, 3)
            cv2.circle(frame, screen_point, 10, config.COLOR_GREEN, cv2.FILLED)
            
            # Instruções
            cv2.putText(frame, f"Ponto {self.current_point_index + 1}/4", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, config.COLOR_YELLOW, 2)
            cv2.putText(frame, "Aponte o dedo indicador aqui", 
                       (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.7, config.COLOR_BLUE, 2)
            cv2.putText(frame, "Pressione ESPACO quando pronto", 
                       (10, 110), cv2.FONT_HERSHEY_SIMPLEX, 0.7, config.COLOR_BLUE, 2)
            
            cv2.imshow("Calibração - Pressione ESPACO para confirmar", frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                print("Calibração cancelada")
                cap.release()
                cv2.destroyAllWindows()
                return False
            elif key == ord(' '):
                # Capturar posição do dedo indicador
                landmark_list = tracker.get_position(frame, hand_no=0)
                if len(landmark_list) > 0:
                    index_pos = tracker.get_finger_position(landmark_list, config.INDEX_TIP)
                    if index_pos:
                        self.calibration_points.append(list(index_pos))
                        print(f"Ponto {self.current_point_index + 1} registrado: {index_pos}")
                        self.current_point_index += 1
                        
                        if self.current_point_index < len(self.screen_points):
                            print(f"Ponto {self.current_point_index + 1}/4: {self._get_point_name(self.current_point_index)}")
                    else:
                        print("Erro: Dedo indicador não detectado. Tente novamente.")
                else:
                    print("Erro: Mão não detectada. Tente novamente.")
        
        cap.release()
        cv2.destroyAllWindows()
        
        if len(self.calibration_points) == 4:
            self.save_calibration()
            print("\nCalibração concluída com sucesso!")
            return True
        else:
            print("\nCalibração incompleta")
            return False
    
    def _get_point_name(self, index):
        """Retorna o nome do ponto de calibração"""
        names = [
            "Canto superior esquerdo",
            "Canto superior direito",
            "Canto inferior esquerdo",
            "Canto inferior direito"
        ]
        return names[index] if index < len(names) else "Desconhecido"
    
    def get_calibrated_position(self, camera_x, camera_y):
        """
        Converte posição da câmera para coordenadas da tela usando calibração
        
        Args:
            camera_x, camera_y: Coordenadas na câmera
            
        Returns:
            Tupla (screen_x, screen_y)
        """
        if not self.calibration_data:
            # Se não houver calibração, usar mapeamento linear padrão
            screen_x = np.interp(camera_x, [0, config.CAMERA_WIDTH], [0, config.SCREEN_WIDTH])
            screen_y = np.interp(camera_y, [0, config.CAMERA_HEIGHT], [0, config.SCREEN_HEIGHT])
            return int(screen_x), int(screen_y)
        
        # Usar transformação perspectiva (homografia)
        try:
            camera_points = np.array(self.calibration_data['camera_points'], dtype=np.float32)
            screen_points = np.array(self.calibration_data['screen_points'], dtype=np.float32)
            
            # Calcular matriz de transformação
            matrix = cv2.getPerspectiveTransform(camera_points, screen_points)
            
            # Aplicar transformação
            point = np.array([[[camera_x, camera_y]]], dtype=np.float32)
            transformed = cv2.perspectiveTransform(point, matrix)
            
            screen_x = int(transformed[0][0][0])
            screen_y = int(transformed[0][0][1])
            
            # Limitar aos limites da tela
            screen_x = max(0, min(screen_x, config.SCREEN_WIDTH - 1))
            screen_y = max(0, min(screen_y, config.SCREEN_HEIGHT - 1))
            
            return screen_x, screen_y
        except Exception as e:
            print(f"Erro na transformação: {e}")
            # Fallback para mapeamento linear
            screen_x = np.interp(camera_x, [0, config.CAMERA_WIDTH], [0, config.SCREEN_WIDTH])
            screen_y = np.interp(camera_y, [0, config.CAMERA_HEIGHT], [0, config.SCREEN_HEIGHT])
            return int(screen_x), int(screen_y)

