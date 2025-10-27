# Quick Start - Mouse Hands

## Instalação Rápida (Mac)

### 1. Abra o Terminal

### 2. Navegue até a pasta do projeto

```bash
cd /Users/ica/Desktop/henrique/mouseHands
```

### 3. Instale as dependências

```bash
pip3 install -r requirements.txt
```

**Isso pode levar alguns minutos na primeira vez.**

### 4. Execute o programa

```bash
python3 main.py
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

Execute o diagnóstico:

```bash
python3 diagnose.py
```

Isso vai mostrar exatamente qual é o problema.

## Permissões de Câmera

Se a câmera não funcionar:

1. **Sistema > Segurança e Privacidade**
2. **Câmera**
3. Permita acesso para **Terminal** ou **Python**

## Ajustar Sensibilidade

Edite `config.py`:

- Aumentar `PINCH_THRESHOLD` = click mais fácil
- Aumentar `SMOOTHING` = mouse mais suave
- Diminuir `CLICK_COOLDOWN` = clicks mais rápidos

## Próximos Passos

- Leia `README.md` para mais detalhes
- Leia `SETUP_MAC.md` para solução de problemas
- Customize `config.py` para sua preferência

