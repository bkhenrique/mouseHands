# Índice de Documentação - Mouse Hands

## Comece Aqui

1. **[QUICK_START.md](QUICK_START.md)** - Guia rápido (5 minutos)
   - Instalação rápida
   - Primeiros passos
   - Controles básicos

2. **[RESUMO_PROJETO.md](RESUMO_PROJETO.md)** - Visão geral do projeto
   - O que foi criado
   - Tecnologias utilizadas
   - Status do projeto

## Instalação

### Por Sistema Operacional

- **[SETUP_MAC.md](SETUP_MAC.md)** - Guia completo para Mac
  - Verificar Python
  - Instalar dependências
  - Permissões de câmera
  - Solução de problemas

- **[SETUP_WINDOWS.md](SETUP_WINDOWS.md)** - Guia completo para Windows
  - Instalar Python
  - Instalar dependências
  - Executar o programa
  - Solução de problemas

- **Linux** - Use os mesmos comandos do Mac

## Como Usar

- **[COMO_USAR.md](COMO_USAR.md)** - Instruções detalhadas
  - Instalação rápida
  - Controles básicos
  - Dicas de uso
  - Ajustes de sensibilidade
  - Solução de problemas
  - Recursos avançados

## Testes

- **[TESTE.md](TESTE.md)** - Guia de testes
  - 10 testes diferentes
  - Checklist de validação
  - Teste de performance
  - Teste de estabilidade

## Referência Técnica

- **[README.md](README.md)** - Documentação técnica completa
  - Funcionalidades
  - Requisitos
  - Configurações
  - Tecnologias
  - Estrutura do projeto

- **[ARQUIVOS.md](ARQUIVOS.md)** - Descrição de todos os arquivos
  - Arquivos principais
  - Arquivos de instalação
  - Arquivos de execução
  - Arquivos de diagnóstico
  - Arquivos de documentação

## Diagnóstico

- **diagnose.py** - Script de diagnóstico
  - Verifica Python
  - Testa importações
  - Verifica câmera
  - Testa módulos locais

Executar: `python3 diagnose.py`

## Arquivos do Projeto

### Código Principal
- `main.py` - Aplicação principal
- `hand_tracker.py` - Rastreamento de mãos
- `gesture_recognizer.py` - Reconhecimento de gestos
- `mouse_controller.py` - Controle do mouse
- `config.py` - Configurações

### Instalação e Execução
- `requirements.txt` - Dependências
- `install.sh` / `install.bat` - Instalação
- `run.sh` / `run.bat` - Execução

### Documentação
- `README.md` - Documentação principal
- `QUICK_START.md` - Guia rápido
- `COMO_USAR.md` - Instruções de uso
- `SETUP_MAC.md` - Guia para Mac
- `SETUP_WINDOWS.md` - Guia para Windows
- `TESTE.md` - Guia de testes
- `ARQUIVOS.md` - Descrição de arquivos
- `RESUMO_PROJETO.md` - Resumo do projeto
- `INDICE.md` - Este arquivo

## Fluxo de Uso Recomendado

```
1. QUICK_START.md
   ↓
2. Instalar (SETUP_MAC.md ou SETUP_WINDOWS.md)
   ↓
3. Executar (run.sh ou run.bat)
   ↓
4. COMO_USAR.md (para aprender controles)
   ↓
5. TESTE.md (para validar)
   ↓
6. config.py (para customizar)
   ↓
7. Explorar código
```

## Solução de Problemas

### Problema: Câmera não abre
- Consulte: SETUP_MAC.md ou SETUP_WINDOWS.md
- Seção: "Câmera não abre"

### Problema: Clicks não funcionam
- Consulte: COMO_USAR.md
- Seção: "Clicks não funcionam"

### Problema: Mouse tremido
- Consulte: COMO_USAR.md
- Seção: "Mouse muito lento ou rápido"

### Problema: Mãos não detectadas
- Consulte: COMO_USAR.md
- Seção: "Mãos não são detectadas"

### Problema: Não sabe por onde começar
- Consulte: QUICK_START.md

### Problema: Quer entender o projeto
- Consulte: RESUMO_PROJETO.md

## Referência Rápida

### Instalar (Mac)
```bash
pip3 install -r requirements.txt
```

### Executar (Mac)
```bash
python3 main.py
```

### Diagnosticar
```bash
python3 diagnose.py
```

### Configurar
Edite `config.py`

## Próximos Passos

1. Leia QUICK_START.md
2. Instale as dependências
3. Execute o programa
4. Customize config.py
5. Explore o código
6. Adicione novos gestos

## Suporte

Se tiver dúvidas:
1. Consulte a documentação apropriada
2. Execute `python3 diagnose.py`
3. Verifique `config.py`

## Versão

Projeto: Mouse Hands v1.0
Data: Outubro 2025
Status: Completo e funcional

---

**Comece agora**: Leia [QUICK_START.md](QUICK_START.md)

