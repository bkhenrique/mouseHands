# Configuração do Mouse Hands no Mac

## Passo 1: Verificar Python

Abra o Terminal e execute:

```bash
python3 --version
```

Você deve ter Python 3.8 ou superior.

## Passo 2: Instalar Dependências

Na pasta do projeto, execute:

```bash
pip3 install -r requirements.txt
```

Ou use o script automático:

```bash
./install.sh
```

## Passo 3: Verificar Instalação

Execute o diagnóstico:

```bash
python3 diagnose.py
```

Todos os testes devem passar com ✓

## Passo 4: Executar o Programa

```bash
python3 main.py
```

Ou use o script:

```bash
./run.sh
```

## Permissões de Câmera no Mac

Se a câmera não funcionar, você pode precisar dar permissão:

1. Vá para **Sistema > Segurança e Privacidade**
2. Clique em **Câmera**
3. Procure por **Terminal** ou **Python** na lista
4. Marque a caixa para permitir acesso à câmera

## Solução de Problemas

### "Câmera não abre"
- Verifique as permissões acima
- Tente alterar `CAMERA_INDEX` em `config.py` (0, 1, 2...)

### "ModuleNotFoundError: No module named 'mediapipe'"
- Execute: `pip3 install mediapipe`

### "ModuleNotFoundError: No module named 'pyautogui'"
- Execute: `pip3 install pyautogui`

### "Janela fecha imediatamente"
- Execute: `python3 diagnose.py` para ver o erro
- Verifique a saída do diagnóstico

## Controles

- **Mover mouse**: Aponte com o dedo indicador
- **Click**: Aproxime polegar e indicador (gesto de pinça)
- **Sair**: Pressione 'q' na janela de vídeo

## Configurações

Edite `config.py` para ajustar:

- `PINCH_THRESHOLD`: Sensibilidade do click (padrão: 40)
- `SMOOTHING`: Suavização do mouse (padrão: 7)
- `CLICK_COOLDOWN`: Tempo entre clicks (padrão: 0.3s)

## Suporte

Se tiver problemas, execute:

```bash
python3 diagnose.py
```

E compartilhe a saída para diagnóstico.

