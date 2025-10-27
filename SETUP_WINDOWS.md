# Configuração do Mouse Hands no Windows

## Passo 1: Instalar Python

1. Baixe Python 3.8 ou superior de: https://www.python.org/downloads/
2. Execute o instalador
3. **IMPORTANTE**: Marque a caixa "Add Python to PATH"
4. Clique em "Install Now"

## Passo 2: Verificar Python

Abra o Prompt de Comando (cmd) e execute:

```cmd
python --version
```

Você deve ver a versão do Python (ex: Python 3.9.6)

## Passo 3: Instalar Dependências

Na pasta do projeto, clique duas vezes em:

```
install.bat
```

Ou abra o Prompt de Comando e execute:

```cmd
pip install -r requirements.txt
```

**Isso pode levar alguns minutos na primeira vez.**

## Passo 4: Executar o Programa

Clique duas vezes em:

```
run.bat
```

Ou abra o Prompt de Comando e execute:

```cmd
python main.py
```

## Pronto!

Você verá uma janela com a câmera ativa. Use suas mãos para controlar o mouse!

## Controles

| Ação | Gesto |
|------|-------|
| Mover mouse | Aponte com o dedo indicador |
| Click | Aproxime polegar e indicador |
| Sair | Pressione 'q' |

## Se não funcionar

### Câmera não abre

1. Verifique se a câmera está conectada
2. Tente alterar `CAMERA_INDEX` em `config.py` (0, 1, 2...)
3. Verifique permissões de câmera em:
   - Configurações > Privacidade e segurança > Câmera

### "Python não é reconhecido"

1. Reinstale Python
2. **Certifique-se de marcar "Add Python to PATH"**
3. Reinicie o computador

### "ModuleNotFoundError"

Abra o Prompt de Comando e execute:

```cmd
pip install mediapipe pyautogui opencv-python numpy
```

## Ajustar Sensibilidade

Edite `config.py`:

- Aumentar `PINCH_THRESHOLD` = click mais fácil
- Aumentar `SMOOTHING` = mouse mais suave
- Diminuir `CLICK_COOLDOWN` = clicks mais rápidos

## Próximos Passos

- Leia `README.md` para mais detalhes
- Customize `config.py` para sua preferência

