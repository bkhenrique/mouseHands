# Arquitetura do Mouse Hands

## Fluxo de Dados

```
CÂMERA
  ↓
[OpenCV] - Captura vídeo
  ↓
[MediaPipe] - Detecta mãos
  ↓
[HandTracker] - Extrai landmarks
  ↓
[GestureRecognizer] - Reconhece gestos
  ↓
[MouseController] - Controla mouse
  ↓
MOUSE DO COMPUTADOR
```

## Componentes Principais

### 1. HandTracker (hand_tracker.py)
```
Responsabilidades:
- Inicializar MediaPipe
- Processar frames de vídeo
- Detectar landmarks das mãos
- Retornar posições dos dedos

Entrada: Frame de vídeo (BGR)
Saída: Lista de landmarks [id, x, y]
```

### 2. GestureRecognizer (gesture_recognizer.py)
```
Responsabilidades:
- Calcular distâncias entre dedos
- Detectar gesto de pinça
- Gerenciar cooldown de clicks
- Reconhecer estado do gesto

Entrada: Posições dos dedos
Saída: Ações (click, scroll, etc.)
```

### 3. MouseController (mouse_controller.py)
```
Responsabilidades:
- Mapear coordenadas câmera → tela
- Suavizar movimento do mouse
- Executar clicks
- Controlar scroll

Entrada: Coordenadas e ações
Saída: Movimentos do mouse
```

### 4. Config (config.py)
```
Responsabilidades:
- Armazenar constantes
- Definir parâmetros
- Centralizar configurações

Entrada: Nenhuma
Saída: Valores de configuração
```

## Loop Principal (main.py)

```python
while True:
    1. Capturar frame da câmera
    2. Detectar mãos (HandTracker)
    3. Extrair landmarks
    4. Reconhecer gestos (GestureRecognizer)
    5. Controlar mouse (MouseController)
    6. Exibir feedback visual
    7. Verificar tecla 'q' para sair
```

## Fluxo de Detecção de Mãos

```
Frame de Vídeo
    ↓
[Converter BGR → RGB]
    ↓
[MediaPipe.process()]
    ↓
[Extrair landmarks]
    ↓
[Desenhar landmarks]
    ↓
Frame com landmarks
```

## Fluxo de Reconhecimento de Gestos

```
Landmarks da Mão
    ↓
[Extrair posição do polegar]
[Extrair posição do indicador]
    ↓
[Calcular distância]
    ↓
[Comparar com PINCH_THRESHOLD]
    ↓
[Gesto de Pinça?]
    ├─ SIM → [Verificar cooldown]
    │         ├─ OK → [Executar click]
    │         └─ Não → [Ignorar]
    └─ NÃO → [Nenhuma ação]
```

## Fluxo de Controle do Mouse

```
Posição do Indicador (x, y)
    ↓
[Mapear para coordenadas da tela]
    ↓
[Aplicar suavização]
    ↓
[Mover mouse]
    ↓
Cursor na tela
```

## Estrutura de Dados

### Landmark
```python
{
    'id': int,      # 0-20 (21 pontos da mão)
    'x': int,       # Coordenada X em pixels
    'y': int        # Coordenada Y em pixels
}
```

### Gesto
```python
{
    'tipo': str,           # 'pinching', 'open', 'none'
    'confianca': float,    # 0.0 - 1.0
    'timestamp': float     # Tempo do gesto
}
```

## Dependências Entre Módulos

```
main.py
├── hand_tracker.py
│   └── mediapipe
│   └── opencv-python
│   └── config.py
│
├── gesture_recognizer.py
│   └── config.py
│
├── mouse_controller.py
│   ├── pyautogui
│   ├── numpy
│   └── config.py
│
└── config.py
```

## Fluxo de Instalação

```
requirements.txt
    ↓
pip install
    ↓
opencv-python ✓
mediapipe ✓
pyautogui ✓
numpy ✓
    ↓
Pronto para usar
```

## Fluxo de Execução

```
main.py
    ↓
[Inicializar câmera]
    ↓
[Criar HandTracker]
    ↓
[Criar GestureRecognizer]
    ↓
[Criar MouseController]
    ↓
[Loop principal]
    ├─ Capturar frame
    ├─ Detectar mãos
    ├─ Reconhecer gestos
    ├─ Controlar mouse
    └─ Exibir feedback
    ↓
[Limpar recursos]
```

## Configurações e Seus Efeitos

```
CAMERA_INDEX
    ↓
Qual câmera usar (0, 1, 2...)

MIN_DETECTION_CONFIDENCE
    ↓
Qualidade da detecção

PINCH_THRESHOLD
    ↓
Sensibilidade do click

SMOOTHING
    ↓
Suavização do mouse

CLICK_COOLDOWN
    ↓
Tempo entre clicks
```

## Performance

```
Câmera: 30 FPS
    ↓
MediaPipe: ~30ms por frame
    ↓
Gesture Recognition: ~5ms
    ↓
Mouse Control: ~2ms
    ↓
Total: ~37ms (27 FPS)
```

## Tratamento de Erros

```
Erro ao abrir câmera
    ↓
[Mostrar mensagem]
    ↓
[Sugerir soluções]
    ↓
[Encerrar graciosamente]

Erro ao importar módulo
    ↓
[Mostrar qual módulo]
    ↓
[Sugerir instalação]
    ↓
[Encerrar graciosamente]
```

## Extensibilidade

### Adicionar Novo Gesto

1. Editar `gesture_recognizer.py`
2. Adicionar método `detect_novo_gesto()`
3. Chamar em `main.py`
4. Implementar ação em `mouse_controller.py`

### Adicionar Nova Ação

1. Editar `mouse_controller.py`
2. Adicionar método `nova_acao()`
3. Chamar em `main.py`

### Adicionar Nova Configuração

1. Editar `config.py`
2. Adicionar constante
3. Usar em qualquer módulo

## Segurança

```
Entrada: Vídeo da câmera
    ↓
[Validar frame]
    ↓
[Validar landmarks]
    ↓
[Validar gestos]
    ↓
[Executar ação]
```

## Conclusão

A arquitetura é modular, extensível e fácil de entender. Cada componente tem uma responsabilidade clara e bem definida.

