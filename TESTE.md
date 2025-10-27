# Guia de Teste - Mouse Hands

## Teste 1: Verificar Instalação

Execute o diagnóstico:

```bash
python3 diagnose.py  # Mac/Linux
python diagnose.py   # Windows
```

Todos os testes devem passar com ✓

## Teste 2: Iniciar o Programa

```bash
python3 main.py  # Mac/Linux
python main.py   # Windows
```

Você deve ver:
- Mensagem de boas-vindas
- Janela com vídeo da câmera
- Landmarks das mãos desenhados

## Teste 3: Testar Movimento do Mouse

1. Levante a mão para a câmera
2. Aponte com o dedo indicador
3. Mova o dedo indicador
4. O cursor do mouse deve seguir seu dedo

**Esperado**: Cursor se move suavemente

## Teste 4: Testar Click

1. Levante a mão para a câmera
2. Aproxime o polegar e o indicador (gesto de pinça)
3. Mantenha a pinça por um momento
4. Afaste os dedos

**Esperado**: Você verá "Click detectado" no console

## Teste 5: Testar com Duas Mãos

1. Levante ambas as mãos
2. O sistema deve detectar ambas
3. Você verá "Maos detectadas: 2" na tela

**Esperado**: Ambas as mãos são rastreadas

## Teste 6: Testar Sair

1. Pressione a tecla 'q'
2. A janela deve fechar
3. O programa deve encerrar normalmente

**Esperado**: Mensagem "Sistema encerrado com sucesso!"

## Teste 7: Testar Configurações

Edite `config.py` e teste diferentes valores:

### Teste de Sensibilidade de Click

```python
PINCH_THRESHOLD = 30  # Mais fácil fazer click
```

Teste: Fazer clicks deve ser mais fácil

### Teste de Suavização

```python
SMOOTHING = 15  # Mais suave
```

Teste: Mouse deve se mover mais suavemente

### Teste de Câmera Alternativa

```python
CAMERA_INDEX = 1  # Tente outra câmera
```

Teste: Se tiver múltiplas câmeras, tente diferentes índices

## Teste 8: Testar em Diferentes Ambientes

### Teste com Boa Iluminação
- Teste em um ambiente bem iluminado
- Esperado: Detecção rápida e precisa

### Teste com Pouca Iluminação
- Teste em um ambiente escuro
- Esperado: Pode ser mais lento, mas deve funcionar

### Teste com Fundo Contrastante
- Use um fundo diferente da cor das mãos
- Esperado: Melhor detecção

## Teste 9: Teste de Performance

1. Execute o programa
2. Observe o FPS (frames por segundo) na janela
3. Mova as mãos rapidamente
4. Verifique se o rastreamento acompanha

**Esperado**: Rastreamento suave mesmo com movimento rápido

## Teste 10: Teste de Estabilidade

1. Execute o programa
2. Deixe rodando por 5 minutos
3. Faça vários clicks
4. Mova o mouse bastante

**Esperado**: Nenhum travamento ou erro

## Checklist de Testes

- [ ] Diagnóstico passa
- [ ] Programa inicia sem erros
- [ ] Câmera funciona
- [ ] Movimento do mouse funciona
- [ ] Click funciona
- [ ] Duas mãos são detectadas
- [ ] Sair funciona
- [ ] Configurações podem ser alteradas
- [ ] Funciona em diferentes ambientes
- [ ] Performance é boa
- [ ] Programa é estável

## Se Algo Não Funcionar

1. Execute `python3 diagnose.py`
2. Verifique a saída do diagnóstico
3. Consulte `SETUP_MAC.md` ou `SETUP_WINDOWS.md`
4. Verifique `COMO_USAR.md` para solução de problemas

## Próximos Passos

Após confirmar que tudo funciona:

1. Customize `config.py` para sua preferência
2. Explore o código
3. Adicione novos gestos
4. Implemente novos recursos

## Relatório de Teste

Se encontrar problemas, execute:

```bash
python3 diagnose.py > diagnostico.txt
```

E compartilhe o arquivo `diagnostico.txt` para análise.

