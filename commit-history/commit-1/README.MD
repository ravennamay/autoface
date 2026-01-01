# 🎯 AutoFace Tracker

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.12-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

**Sistema inteligente de rastreamento facial em tempo real com gravação**

[Características](#-características) • [Instalação](#-instalação) • [Como Usar](#-como-usar) • [Documentação](#-documentação)

</div>

---

## 📖 Sobre o Projeto

O **AutoFace Tracker** é um sistema de rastreamento facial que detecta e acompanha rostos em tempo real usando sua webcam, com capacidade de gravar as sessões de rastreamento para análise posterior.

Perfeito para projetos de segurança, análise de comportamento, interação humano-computador ou simplesmente para aprender sobre visão computacional!

## ✨ Características

- 🎥 **Detecção em Tempo Real**: Usa algoritmos Haar Cascade do OpenCV para detectar rostos instantaneamente
- 🎯 **Rastreamento Preciso**: Acompanha o movimento facial com alta precisão
- 🔴 **Gravação de Vídeo**: Salva sessões de rastreamento automaticamente
- 📊 **Interface Moderna**: Visualização limpa e minimalista com informações em tempo real
- ⚡ **Alto Desempenho**: Otimizado para processamento rápido e eficiente
- 🛠️ **Configurável**: Fácil ajuste de sensibilidade e parâmetros
- 📁 **Organização Automática**: Vídeos salvos automaticamente com timestamp

## 🚀 Instalação

### Requisitos

- Python 3.8 ou superior
- Webcam

### Passo a Passo

1. **Clone o repositório**
```bash
git clone https://github.com/seu-usuario/autoface-tracker.git
cd autoface-tracker
```

2. **Instale as dependências**
```bash
pip install -r requirements.txt
```

3. **Execute o programa**
```bash
python face_tracker.py
```

## 🎮 Como Usar

### Iniciar o Programa

Basta executar o programa e ele começará a detectar e rastrear seu rosto:

```bash
python face_tracker.py
```

**Controles:**
- `R` - Iniciar/Parar gravação
- `Q` - Sair do programa
- `ESC` - Sair do programa

### Gravação de Vídeos

1. Execute o programa
2. Pressione `R` para iniciar a gravação
3. O status de gravação aparecerá no canto superior esquerdo
4. Pressione `R` novamente para parar
5. O vídeo será salvo automaticamente na pasta `recordings/`

Os vídeos são salvos com timestamp no nome (ex: `tracking_2025-01-15_14-30-45.avi`)

## 📊 Interface

A interface exibe informações em tempo real:

- **Status da Detecção**: Indica se um rosto foi detectado
- **Direção do Movimento**: Mostra para onde o rosto está se movendo
- **Status de Gravação**: Indica quando está gravando e o tempo decorrido
- **FPS**: Taxa de quadros por segundo
- **Dicas**: Instruções de controle na tela

## ⚙️ Configuração

Você pode ajustar os parâmetros no arquivo `config.py`:

```python
# Sensibilidade da detecção
SCALE_FACTOR = 1.1        # Menor = mais sensível
MIN_NEIGHBORS = 3         # Menor = mais detecções

# Limiar de movimento
MOVEMENT_THRESHOLD = 10   # Pixels mínimos para detectar movimento

# Configurações de gravação
RECORDINGS_DIR = "recordings"
VIDEO_CODEC = 'XVID'
RECORDING_FPS = 20.0
USE_TIMESTAMP_IN_FILENAME = True
```

## 📁 Estrutura de Arquivos

```
autoface-tracker/
├── face_tracker.py      # Programa principal
├── config.py            # Configurações
├── requirements.txt     # Dependências
├── recordings/          # Vídeos gravados (criado automaticamente)
├── README.md
├── QUICK_START.md
└── LICENSE
```

## 🛠️ Tecnologias Utilizadas

- **Python 3.8+** - Linguagem principal
- **OpenCV** - Processamento de imagem e detecção facial
- **NumPy** - Operações numéricas

## 📈 Possíveis Melhorias Futuras

- [ ] Rastreamento de múltiplos rostos
- [ ] Detecção de expressões faciais
- [ ] Interface web para controle remoto
- [ ] Reconhecimento facial (identificação de pessoas)
- [ ] Suporte a diferentes modelos de detecção (DNN, MediaPipe)
- [ ] Estatísticas e logs de rastreamento
- [ ] Exportação em diferentes formatos de vídeo
- [ ] Detecção de emoções
- [ ] Análise de atenção e foco

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer um Fork do projeto
2. Criar uma branch para sua feature (`git checkout -b feature/NovaFuncionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/NovaFuncionalidade`)
5. Abrir um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👤 Autor

Criado com ❤️ para a comunidade de visão computacional.

## 🌟 Agradecimentos

- OpenCV por suas poderosas ferramentas de visão computacional
- Todos os contribuidores que ajudam a melhorar este projeto

---

<div align="center">

**Se este projeto foi útil, considere dar uma ⭐!**

</div>
