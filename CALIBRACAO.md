# Calibração do Mouse Hands

## Por que calibrar?

A calibração mapeia a posição da sua câmera para as coordenadas da sua tela. Isso garante que:
- O cursor siga exatamente seu dedo
- Não haja deslocamento ou distorção
- O sistema funcione com precisão

## Como Calibrar

### Método 1: Calibração Automática (Recomendado)

1. Execute o programa:
   ```bash
   python3 main.py
   ```

2. Quando o programa iniciar, pressione **'c'** para calibrar

3. Você verá 4 pontos verdes nos cantos da tela:
   - Canto superior esquerdo
   - Canto superior direito
   - Canto inferior esquerdo
   - Canto inferior direito

4. Para cada ponto:
   - Aponte com o **dedo indicador** para o ponto verde
   - Pressione **ESPAÇO** para confirmar
   - O sistema registrará a posição

5. Após calibrar os 4 pontos, os dados serão salvos em `calibration_data.json`

### Método 2: Recalibrar Durante a Execução

1. Durante a execução, pressione **'c'** a qualquer momento
2. Siga os mesmos passos acima
3. Os dados antigos serão substituídos

## Dicas para Melhor Calibração

### Posicionamento
- Sente-se confortavelmente
- Mantenha a câmera em um ângulo fixo
- Não mova a câmera durante a calibração

### Iluminação
- Use boa iluminação
- Evite sombras nas mãos
- Evite luz direta na câmera

### Precisão
- Aponte exatamente para o centro do ponto verde
- Mantenha o dedo indicador bem visível
- Não se mova enquanto pressiona ESPAÇO

### Ambiente
- Use um fundo contrastante
- Evite objetos que pareçam mãos
- Mantenha a câmera limpa

## Verificar Calibração

Após calibrar, você verá na tela:
- **Status: Calibrado** - Calibração ativa
- **Status: Nao calibrado** - Usando mapeamento padrão

## Resetar Calibração

Para resetar e usar o mapeamento padrão:

1. Delete o arquivo `calibration_data.json`
2. Reinicie o programa
3. Pressione 'c' para recalibrar

## Solução de Problemas

### "Dedo indicador não detectado"
- Melhore a iluminação
- Aproxime mais a mão da câmera
- Certifique-se de que o dedo está bem visível

### "Mão não detectada"
- Melhore a iluminação
- Levante a mão mais para a câmera
- Tente um fundo diferente

### Calibração imprecisa
- Repita a calibração
- Aponte mais precisamente para o centro do ponto
- Mantenha a câmera fixa

### Cursor deslocado após calibração
- Recalibre
- Verifique se a câmera não se moveu
- Tente em um ambiente melhor iluminado

## Dados de Calibração

Os dados são salvos em `calibration_data.json`:

```json
{
  "camera_points": [
    [x1, y1],
    [x2, y2],
    [x3, y3],
    [x4, y4]
  ],
  "screen_points": [
    [50, 50],
    [1870, 50],
    [50, 1030],
    [1870, 1030]
  ]
}
```

Você pode editar manualmente se necessário.

## Otimizações Implementadas

### Resolução Reduzida
- Câmera: 480x360 (antes: 640x480)
- Mais rápido e menos travamentos

### Detecção Otimizada
- Confiança mínima reduzida para melhor detecção
- Apenas 1 mão detectada (antes: 2)
- Processamento mais eficiente

### Suavização Melhorada
- Suavização aumentada para movimento mais fluido
- Menos tremulação do cursor

### Skip de Frames
- Processa nem todos os frames
- Reduz carga do processador

## Próximos Passos

1. Calibre o sistema
2. Teste o movimento do mouse
3. Ajuste `config.py` se necessário
4. Divirta-se!

## Contato

Se tiver problemas com calibração:
1. Execute `python3 diagnose.py`
2. Consulte `COMO_USAR.md`
3. Verifique `SETUP_MAC.md` ou `SETUP_WINDOWS.md`

