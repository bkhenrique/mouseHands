"""
MouseController - Controle do mouse usando PyAutoGUI
"""

import pyautogui
import numpy as np
import config


class MouseController:
    def __init__(self):
        pyautogui.FAILSAFE = True
        
        self.screen_width, self.screen_height = pyautogui.size()
        
        self.smoothing_x = []
        self.smoothing_y = []
        self.smoothing_size = config.SMOOTHING
        
    def map_coordinates(self, x, y, frame_width, frame_height):
        """
        Mapeia coordenadas da câmera para coordenadas da tela
        
        Args:
            x, y: Coordenadas na imagem da câmera
            frame_width, frame_height: Dimensões do frame da câmera
            
        Returns:
            Tupla (screen_x, screen_y)
        """
        screen_x = np.interp(x, [0, frame_width], [0, self.screen_width])
        screen_y = np.interp(y, [0, frame_height], [0, self.screen_height])
        
        return int(screen_x), int(screen_y)
    
    def smooth_movement(self, x, y):
        """
        Suaviza o movimento do mouse usando média móvel
        
        Args:
            x, y: Coordenadas brutas
            
        Returns:
            Tupla (smooth_x, smooth_y)
        """
        self.smoothing_x.append(x)
        self.smoothing_y.append(y)
        
        if len(self.smoothing_x) > self.smoothing_size:
            self.smoothing_x.pop(0)
            self.smoothing_y.pop(0)
        
        smooth_x = int(np.mean(self.smoothing_x))
        smooth_y = int(np.mean(self.smoothing_y))
        
        return smooth_x, smooth_y
    
    def move_mouse(self, x, y, frame_width, frame_height):
        """
        Move o mouse para a posição especificada

        Args:
            x, y: Coordenadas na imagem da câmera
            frame_width, frame_height: Dimensões do frame
        """
        screen_x, screen_y = self.map_coordinates(x, y, frame_width, frame_height)

        smooth_x, smooth_y = self.smooth_movement(screen_x, screen_y)

        pyautogui.moveTo(smooth_x, smooth_y, duration=0)

    def move_mouse_direct(self, screen_x, screen_y):
        """
        Move o mouse diretamente para coordenadas da tela (já mapeadas)

        Args:
            screen_x, screen_y: Coordenadas já mapeadas para a tela
        """
        smooth_x, smooth_y = self.smooth_movement(screen_x, screen_y)
        pyautogui.moveTo(smooth_x, smooth_y, duration=0)
    
    def click(self):
        """
        Executa um click do mouse
        """
        pyautogui.click()
    
    def right_click(self):
        """
        Executa um click direito do mouse
        """
        pyautogui.rightClick()
    
    def scroll(self, amount):
        """
        Executa scroll
        
        Args:
            amount: Quantidade de scroll (positivo = cima, negativo = baixo)
        """
        if amount != 0:
            pyautogui.scroll(amount * 10)
    
    def drag(self, x, y, frame_width, frame_height):
        """
        Arrasta o mouse (movimento com botão pressionado)
        
        Args:
            x, y: Coordenadas na imagem da câmera
            frame_width, frame_height: Dimensões do frame
        """
        screen_x, screen_y = self.map_coordinates(x, y, frame_width, frame_height)
        smooth_x, smooth_y = self.smooth_movement(screen_x, screen_y)
        pyautogui.dragTo(smooth_x, smooth_y, duration=0, button='left')

