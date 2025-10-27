"""
GestureRecognizer - Reconhecimento de gestos das mãos
"""

import math
import time
import config


class GestureRecognizer:
    def __init__(self):
        self.last_click_time = 0
        self.is_clicking = False
        self.last_scroll_y = None
        
    def calculate_distance(self, point1, point2):
        """
        Calcula a distância euclidiana entre dois pontos
        
        Args:
            point1: Tupla (x, y)
            point2: Tupla (x, y)
            
        Returns:
            Distância entre os pontos
        """
        if point1 is None or point2 is None:
            return float('inf')
        
        x1, y1 = point1
        x2, y2 = point2
        return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    
    def is_pinching(self, thumb_pos, index_pos):
        """
        Verifica se está fazendo gesto de pinça (aproximar polegar e indicador)
        
        Args:
            thumb_pos: Posição do polegar (x, y)
            index_pos: Posição do indicador (x, y)
            
        Returns:
            True se está fazendo pinça
        """
        distance = self.calculate_distance(thumb_pos, index_pos)
        return distance < config.PINCH_THRESHOLD
    
    def detect_click(self, thumb_pos, index_pos):
        """
        Detecta gesto de click (pinça com cooldown)
        
        Args:
            thumb_pos: Posição do polegar
            index_pos: Posição do indicador
            
        Returns:
            True se deve executar click
        """
        current_time = time.time()
        is_pinching = self.is_pinching(thumb_pos, index_pos)
        
        if is_pinching and not self.is_clicking:
            if current_time - self.last_click_time > config.CLICK_COOLDOWN:
                self.is_clicking = True
                self.last_click_time = current_time
                return True
        elif not is_pinching:
            self.is_clicking = False
        
        return False
    
    def detect_scroll(self, index_pos):
        """
        Detecta movimento de scroll vertical
        
        Args:
            index_pos: Posição atual do indicador (x, y)
            
        Returns:
            Valor do scroll (positivo para cima, negativo para baixo) ou 0
        """
        if index_pos is None:
            self.last_scroll_y = None
            return 0
        
        _, current_y = index_pos
        
        if self.last_scroll_y is None:
            self.last_scroll_y = current_y
            return 0
        
        delta_y = self.last_scroll_y - current_y
        
        if abs(delta_y) > config.SCROLL_SENSITIVITY:
            scroll_amount = int(delta_y / config.SCROLL_SENSITIVITY)
            self.last_scroll_y = current_y
            return scroll_amount
        
        return 0
    
    def get_gesture_state(self, thumb_pos, index_pos):
        """
        Retorna o estado atual do gesto
        
        Returns:
            String descrevendo o estado: 'pinching', 'open', 'none'
        """
        if thumb_pos is None or index_pos is None:
            return 'none'
        
        if self.is_pinching(thumb_pos, index_pos):
            return 'pinching'
        
        return 'open'

