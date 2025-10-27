# Mouse Hands

Controle o mouse do seu computador usando suas mãos através da webcam! Um projeto Python multiplataforma que usa visão computacional para rastrear suas mãos e converter gestos em comandos do mouse.

## Funcionalidades

- **Mover o mouse**: Mova seu dedo indicador para controlar o cursor
- **Click**: Aproxime o polegar e o indicador (gesto de pinça)
- **Rastreamento em tempo real**: Detecção rápida e precisa de mãos
- **Multiplataforma**: Funciona em Windows, Mac e Linux
- **Configurável**: Ajuste sensibilidade e comportamento facilmente
- **Diagnóstico integrado**: Script para verificar se tudo está funcionando

## Requisitos

- Python 3.8 ou superior
- Webcam
- Sistema operacional: Windows, macOS ou Linux

## Instalação Rápida

### Mac/Linux
```bash
pip3 install -r requirements.txt
python3 main.py
```

### Windows
1. Clique duas vezes em `install.bat`
2. Clique duas vezes em `run.bat`

## Como Usar

1. Execute o programa:
   - **Mac/Linux**: `python3 main.py`
   - **Windows**: Clique em `run.bat`

2. Aguarde a câmera inicializar

3. Use seus gestos:
   - **Mover mouse**: Aponte com o dedo indicador
   - **Click**: Aproxime polegar e indicador (gesto de pinça)
   - **Sair**: Pressione 'q'

## Configurações

Você pode ajustar as configurações no arquivo `config.py`:

| Configuração | Padrão | Descrição |
|---|---|---|
| `PINCH_THRESHOLD` | 40 | Sensibilidade do gesto de pinça (menor = mais fácil) |
| `SMOOTHING` | 7 | Suavização do movimento (maior = mais suave) |
| `CLICK_COOLDOWN` | 0.3 | Tempo mínimo entre clicks (em segundos) |
| `MIN_DETECTION_CONFIDENCE` | 0.7 | Confiança mínima para detecção de mãos |
| `CAMERA_INDEX` | 0 | Índice da câmera (0, 1, 2...) |

## Tecnologias Utilizadas

- **OpenCV**: Captura de vídeo da webcam
- **MediaPipe**: Detecção e rastreamento de mãos com IA
- **PyAutoGUI**: Controle multiplataforma do mouse
- **NumPy**: Cálculos matemáticos e processamento de dados

## Estrutura do Projeto

```
mouseHands/
├── main.py                    # Aplicação principal
├── hand_tracker.py            # Rastreamento de mãos (MediaPipe)
├── gesture_recognizer.py      # Reconhecimento de gestos
├── mouse_controller.py        # Controle do mouse (PyAutoGUI)
├── config.py                  # Configurações ajustáveis
├── diagnose.py                # Script de diagnóstico
├── requirements.txt           # Dependências Python
├── install.sh / install.bat   # Scripts de instalação
├── run.sh / run.bat           # Scripts de execução
├── README.md                  # Este arquivo
├── QUICK_START.md             # Guia rápido
├── COMO_USAR.md               # Instruções de uso
├── SETUP_MAC.md               # Guia para Mac
└── SETUP_WINDOWS.md           # Guia para Windows
```

## Solução de Problemas

### Câmera não abre
- Verifique se a webcam está conectada
- Tente alterar `CAMERA_INDEX` em `config.py` (0, 1, 2...)
- No Mac, verifique permissões: Sistema > Segurança e Privacidade > Câmera

### Mouse muito sensível ou lento
- Ajuste `SMOOTHING` em `config.py` (valores maiores = mais suave)

### Clicks não funcionam
- Ajuste `PINCH_THRESHOLD` em `config.py` (valores menores = mais fácil)
- Certifique-se de aproximar bem o polegar e indicador

### Mãos não são detectadas
- Melhore a iluminação
- Reduza `MIN_DETECTION_CONFIDENCE` em `config.py`

### Executar Diagnóstico
```bash
python3 diagnose.py  # Mac/Linux
python diagnose.py   # Windows
```

## Próximos Passos

- Customize `config.py` para sua preferência
- Explore o código e adicione novos gestos
- Implemente scroll, zoom, click direito, etc.

## Licença

Projeto de código aberto para fins educacionais.

