# 🚀 Guia Rápido de Início

## Para Começar Agora

### 1️⃣ Instalação Rápida

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/autoface-tracker.git
cd autoface-tracker

# Instale as dependências
pip install -r requirements.txt
```

### 2️⃣ Execute o Programa

```bash
python face_tracker.py
```

**É isso!** O programa irá:
- ✅ Detectar automaticamente sua webcam
- ✅ Começar a rastrear seu rosto
- ✅ Permitir gravação com apenas um toque

### 3️⃣ Controles

| Tecla | Ação |
|-------|------|
| `R` | Iniciar/Parar gravação |
| `Q` | Sair do programa |
| `ESC` | Sair do programa |

---

## 🎯 Primeiro Teste

1. **Execute o programa:**
   ```bash
   python face_tracker.py
   ```

2. **Observe a janela:**
   - Seu rosto deve ser detectado e marcado com um retângulo verde
   - O centro do rosto é marcado com um ponto azul
   - Movimente-se para esquerda/direita e veja as informações mudarem

3. **Interface exibe:**
   - ✅/❌ Status de detecção
   - 🔄 Direção do movimento
   - 📊 FPS (desempenho)
   - 🔴 Status de gravação (quando ativa)

---

## 🔴 Testando a Gravação

### Gravando uma Sessão:

1. **Execute o programa:**
   ```bash
   python face_tracker.py
   ```

2. **Pressione `R`:**
   - Veja "🔴 REC" aparecer no canto superior esquerdo
   - O tempo de gravação é exibido em tempo real

3. **Movimente-se e interaja**

4. **Pressione `R` novamente para parar**

5. **Verifique seu vídeo:**
   ```bash
   ls recordings/
   # Você verá: tracking_2025-01-15_14-30-45.avi
   ```

---

## ⚙️ Personalize Rapidamente

Edite `config.py` para ajustar:

```python
# Mais sensível a pequenos movimentos
MOVEMENT_THRESHOLD = 5

# Detecção mais agressiva
MIN_NEIGHBORS = 2

# Mudar diretório de gravações
RECORDINGS_DIR = "meus_videos"

# Usar numeração ao invés de timestamp
USE_TIMESTAMP_IN_FILENAME = False
```

---

## 🆘 Problemas Comuns

| Problema | Solução |
|----------|---------|
| "Câmera não encontrada" | Verifique se sua webcam está conectada e não está em uso |
| Detecção ruim | Melhore a iluminação do ambiente |
| FPS baixo | Diminua resolução em `config.py` |
| Gravação não inicia | Verifique permissões de escrita na pasta |

---

## 📚 Próximos Passos

- 📖 Leia o [README.md](README.md) completo
- ⚙️ Personalize em [config.py](config.py)
- 📁 Veja seus vídeos gravados em `recordings/`
- 💡 Experimente diferentes configurações

---

## 💬 Precisa de Ajuda?

Abra uma issue no GitHub ou consulte a documentação completa!

**Divirta-se! 🎉**
