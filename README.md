# 🎯 AutoFace Tracker

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.12-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

[Características](#-características) • [Instalação](#-instalação) • [Como Usar](#-como-usar) • [Documentação](#-documentação)

</div>

---

## 📖 Sobre o Projeto

O **AutoFace Tracker** é um sistema de rastreamento facial que detecta e acompanha rostos em tempo real usando sua webcam. Quando conectado a um Arduino com motor de passo, o sistema pode fisicamente seguir o movimento do rosto, criando uma experiência interativa.

Perfeito para projetos de robótica, segurança, interação humano-computador ou simplesmente para aprender sobre visão computacional!

## ✨ Características

- 🎥 **Detecção em Tempo Real**: Usa algoritmos Haar Cascade do OpenCV para detectar rostos instantaneamente
- 🎯 **Rastreamento Preciso**: Acompanha o movimento facial com alta precisão
- 🤖 **Integração Arduino**: Controla motor de passo para seguir o rosto fisicamente
- 🔄 **Modo Simulação**: Funciona sem Arduino para testes e desenvolvimento
- 📊 **Interface Moderna**: Visualização limpa e minimalista com informações em tempo real
- ⚡ **Alto Desempenho**: Otimizado para processamento rápido e eficiente
- 🛠️ **Configurável**: Fácil ajuste de sensibilidade e parâmetros

## 🚀 Instalação

### Requisitos

- Python 3.8 ou superior
- Webcam
- (Opcional) Arduino Uno + Motor de Passo 28BYJ-48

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

### Modo Básico (Sem Arduino)

Basta executar o programa e ele começará a detectar e rastrear seu rosto:

```bash
python face_tracker.py
```

**Controles:**
- `Q` - Sair do programa
- `ESC` - Sair do programa

## 📊 Interface

A interface exibe informações em tempo real:

- **Status da Detecção**: Indica se um rosto foi detectado
- **Direção do Movimento**: Mostra para onde o rosto está se movendo
- **Comando do Motor**: Ângulo de rotação enviado ao Arduino
- **FPS**: Taxa de quadros por segundo
- **Status de Conexão**: Arduino conectado ou modo simulação

## ⚙️ Configuração

Você pode ajustar os parâmetros no arquivo `config.py`:

```python
# Sensibilidade da detecção
SCALE_FACTOR = 1.1        # Menor = mais sensível
MIN_NEIGHBORS = 3         # Menor = mais detecções

# Limiar de movimento
MOVEMENT_THRESHOLD = 10   # Pixels mínimos para ativar rotação

# Ângulos de rotação
LEFT_ROTATION = -25       # Graus para esquerda
RIGHT_ROTATION = 25       # Graus para direita
```

## 📚 Documentação

- [config.py](config.py) - Parâmetros configuráveis

## 🛠️ Tecnologias Utilizadas

- **Python 3.8+** - Linguagem principal
- **OpenCV** - Processamento de imagem e detecção facial
- **NumPy** - Operações numéricas

## 📈 Possíveis melhorias futuras

- [ ] Rastreamento de múltiplos rostos
- [ ] Detecção de expressões faciais
- [ ] Gravação de sessões
- [ ] Interface web para controle remoto
- [ ] Suporte a diferentes modelos de detecção (DNN, MediaPipe)
- [ ] Estatísticas e logs de rastreamento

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

Criado com ❤️ para a comunidade de visão computacional e robótica.

## 🌟 Agradecimentos

- OpenCV por suas poderosas ferramentas de visão computacional
- Comunidade Arduino pela documentação e suporte
- Todos os contribuidores que ajudam a melhorar este projeto

---

<div align="center">

**Se este projeto foi útil, considere dar uma ⭐!**

</div>
