# Como Usar o Mouse Hands

## Instalação Rápida

### Mac
```bash
pip3 install -r requirements.txt
python3 main.py
```

### Windows
1. Clique duas vezes em `install.bat`
2. Clique duas vezes em `run.bat`

### Linux
```bash
pip3 install -r requirements.txt
python3 main.py
```

## Controles Básicos

### Mover o Mouse
- Aponte com o **dedo indicador** para a câmera
- O cursor do mouse seguirá seu dedo

### Click (Botão Esquerdo)
- Aproxime o **polegar** e o **indicador** (gesto de pinça)
- Quando estiverem próximos, será registrado um click
- Afaste os dedos para soltar

### Sair do Programa
- Pressione a tecla **'q'** na janela de vídeo

## Dicas de Uso

### Para Melhor Rastreamento
1. Certifique-se de ter boa iluminação
2. Mantenha as mãos visíveis para a câmera
3. Use um fundo contrastante (não use a mesma cor das mãos)

### Ajustar Sensibilidade

Edite o arquivo `config.py`:

```python
# Sensibilidade do gesto de pinça (quanto menor, mais fácil fazer click)
PINCH_THRESHOLD = 40  # Padrão: 40

# Suavização do movimento (quanto maior, mais suave)
SMOOTHING = 7  # Padrão: 7

# Tempo mínimo entre clicks (em segundos)
CLICK_COOLDOWN = 0.3  # Padrão: 0.3
```

### Exemplos de Ajustes

**Se o click é muito difícil:**
```python
PINCH_THRESHOLD = 30  # Reduzir para 30
```

**Se o mouse é muito tremido:**
```python
SMOOTHING = 15  # Aumentar para 15
```

**Se quer fazer clicks mais rápidos:**
```python
CLICK_COOLDOWN = 0.1  # Reduzir para 0.1
```

## Solução de Problemas

### Câmera não abre
1. Verifique se a câmera está conectada
2. Tente alterar `CAMERA_INDEX` em `config.py`:
   ```python
   CAMERA_INDEX = 0  # Tente 0, 1, 2, etc.
   ```

### Mãos não são detectadas
1. Melhore a iluminação
2. Aproxime as mãos da câmera
3. Reduza `MIN_DETECTION_CONFIDENCE` em `config.py`:
   ```python
   MIN_DETECTION_CONFIDENCE = 0.5  # Padrão: 0.7
   ```

### Mouse muito lento ou rápido
- Ajuste `SMOOTHING` em `config.py`

### Clicks não funcionam
- Ajuste `PINCH_THRESHOLD` em `config.py`
- Certifique-se de aproximar bem o polegar e indicador

## Executar Diagnóstico

Se tiver problemas, execute:

```bash
python3 diagnose.py  # Mac/Linux
python diagnose.py   # Windows
```

Isso vai mostrar exatamente qual é o problema.

## Recursos Avançados

### Usar Duas Mãos
O sistema detecta até 2 mãos. Você pode usar ambas para:
- Controlar com uma mão
- Usar a outra para gestos adicionais (em desenvolvimento)

### Personalizar Gestos
Edite `gesture_recognizer.py` para adicionar novos gestos:
- Scroll vertical
- Zoom
- Click direito
- Arrastar e soltar

## Próximos Passos

1. Customize `config.py` para sua preferência
2. Explore os arquivos do código
3. Adicione novos gestos conforme necessário

## Suporte

Para mais informações, consulte:
- `README.md` - Documentação completa
- `SETUP_MAC.md` - Guia específico para Mac
- `SETUP_WINDOWS.md` - Guia específico para Windows

