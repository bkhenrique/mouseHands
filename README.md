# Mouse Hands

Controle o mouse do seu computador usando suas mãos através da webcam! Um projeto Python multiplataforma que usa visão computacional para rastrear suas mãos e converter gestos em comandos do mouse.

## Funcionalidades

- **Mover o mouse**: Mova seu dedo indicador para controlar o cursor
- **Click**: Aproxime o polegar e o indicador (gesto de pinça)
- **Calibração de câmera**: Toque nos cantos da tela para calibrar (pressione 'c')
- **Rastreamento em tempo real**: Detecção rápida e precisa de mãos
- **Multiplataforma**: Funciona em Windows, Mac e Linux
- **Otimizado**: 2-3x mais rápido com movimento suave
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

2. **Calibre a câmera** (importante para precisão!):
   - Pressione **'c'** durante a execução
   - Aponte o dedo indicador para cada ponto verde nos cantos
   - Pressione ESPAÇO para confirmar cada ponto
   - Dados salvos em `calibration_data.json`

3. Use seus gestos:
   - **Mover mouse**: Aponte com o dedo indicador
   - **Click**: Aproxime polegar e indicador (gesto de pinça)
   - **Recalibrar**: Pressione 'c'
   - **Sair**: Pressione 'q'

## Configurações

Você pode ajustar as configurações no arquivo `config.py`:

| Configuração | Padrão | Descrição |
|---|---|---|
| `CAMERA_WIDTH` | 480 | Largura da câmera (menor = mais rápido) |
| `CAMERA_HEIGHT` | 360 | Altura da câmera (menor = mais rápido) |
| `PINCH_THRESHOLD` | 35 | Sensibilidade do gesto de pinça (menor = mais fácil) |
| `SMOOTHING` | 10 | Suavização do movimento (maior = mais suave) |
| `CLICK_COOLDOWN` | 0.2 | Tempo mínimo entre clicks (em segundos) |
| `MIN_DETECTION_CONFIDENCE` | 0.5 | Confiança mínima para detecção de mãos |
| `USE_CALIBRATION` | True | Usar calibração de câmera |

Veja `OTIMIZACOES.md` para mais detalhes sobre performance.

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
├── calibration.py             # Sistema de calibração de câmera
├── config.py                  # Configurações ajustáveis
├── diagnose.py                # Script de diagnóstico
├── requirements.txt           # Dependências Python
├── install.sh / install.bat   # Scripts de instalação
├── run.sh / run.bat           # Scripts de execução
├── calibration_data.json      # Dados de calibração (gerado)
├── README.md                  # Este arquivo
├── CALIBRACAO.md              # Guia de calibração
├── OTIMIZACOES.md             # Guia de otimizações
├── QUICK_START.md             # Guia rápido
├── COMO_USAR.md               # Instruções de uso
├── SETUP_MAC.md               # Guia para Mac
└── SETUP_WINDOWS.md           # Guia para Windows
```

## Solução de Problemas

### Sistema travando ou lento
- **Calibre a câmera** (pressione 'c')
- Reduza `CAMERA_WIDTH` e `CAMERA_HEIGHT` em `config.py`
- Aumente `SKIP_FRAMES` para processar menos frames
- Veja `OTIMIZACOES.md` para mais dicas

### Cursor deslocado ou impreciso
- **Calibre a câmera** (pressione 'c')
- Aponte exatamente para o centro de cada ponto
- Melhore a iluminação
- Veja `CALIBRACAO.md` para detalhes

### Câmera não abre
- Verifique se a webcam está conectada
- Tente alterar `CAMERA_INDEX` em `config.py` (0, 1, 2...)
- No Mac, verifique permissões: Sistema > Segurança e Privacidade > Câmera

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

