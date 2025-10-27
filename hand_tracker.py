"""
HandTracker - Rastreamento de mãos usando MediaPipe
"""

import cv2
import mediapipe as mp
import config


class HandTracker:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=config.MAX_NUM_HANDS,
            min_detection_confidence=config.MIN_DETECTION_CONFIDENCE,
            min_tracking_confidence=config.MIN_TRACKING_CONFIDENCE
        )
        self.mp_draw = mp.solutions.drawing_utils
        self.results = None
        
    def find_hands(self, frame, draw=True):
        """
        Detecta mãos no frame
        
        Args:
            frame: Frame da câmera (BGR)
            draw: Se True, desenha os landmarks na imagem
            
        Returns:
            Frame processado
        """
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(frame_rgb)
        
        if self.results.multi_hand_landmarks and draw:
            for hand_landmarks in self.results.multi_hand_landmarks:
                self.mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    self.mp_hands.HAND_CONNECTIONS
                )
        
        return frame
    
    def get_position(self, frame, hand_no=0):
        """
        Obtém as posições dos landmarks da mão
        
        Args:
            frame: Frame da câmera
            hand_no: Índice da mão (0 para primeira mão detectada)
            
        Returns:
            Lista de landmarks com [id, x, y]
        """
        landmark_list = []
        
        if self.results.multi_hand_landmarks:
            if hand_no < len(self.results.multi_hand_landmarks):
                hand = self.results.multi_hand_landmarks[hand_no]
                
                for id, landmark in enumerate(hand.landmark):
                    height, width, _ = frame.shape
                    cx, cy = int(landmark.x * width), int(landmark.y * height)
                    landmark_list.append([id, cx, cy])
        
        return landmark_list
    
    def get_hand_count(self):
        """
        Retorna o número de mãos detectadas
        """
        if self.results.multi_hand_landmarks:
            return len(self.results.multi_hand_landmarks)
        return 0
    
    def get_finger_position(self, landmark_list, finger_tip_id):
        """
        Obtém a posição de um dedo específico
        
        Args:
            landmark_list: Lista de landmarks
            finger_tip_id: ID do landmark da ponta do dedo
            
        Returns:
            Tupla (x, y) ou None se não encontrado
        """
        for landmark in landmark_list:
            if landmark[0] == finger_tip_id:
                return (landmark[1], landmark[2])
        return None

