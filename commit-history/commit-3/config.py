"""
Arquivo de Configuração - AutoFace Tracker

Ajuste estes parâmetros de acordo com suas necessidades:
- Sensibilidade da detecção facial
- Thresholds de movimento
- Ângulos de rotação do motor
- Configurações de vídeo
"""

# ============================================================================
# CONFIGURAÇÕES DE DETECÇÃO FACIAL
# ============================================================================

# Factor de escala para detecção
# Valores menores = mais sensível (mais lento, mas detecta rostos menores)
# Valores maiores = menos sensível (mais rápido, mas pode perder rostos pequenos)
# Recomendado: 1.05 - 1.3
SCALE_FACTOR = 1.1

# Número mínimo de vizinhos para confirmar detecção
# Valores menores = mais detecções (pode ter falsos positivos)
# Valores maiores = menos detecções (mais preciso, mas pode perder rostos)
# Recomendado: 3 - 6
MIN_NEIGHBORS = 3

# Tamanho mínimo do rosto a ser detectado (largura, altura) em pixels
MIN_FACE_SIZE = (30, 30)

# ============================================================================
# CONFIGURAÇÕES DE VÍDEO
# ============================================================================

# Resolução da câmera
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# ============================================================================
# CONFIGURAÇÕES DE MOVIMENTO E RASTREAMENTO
# ============================================================================

# Threshold de movimento em pixels
# Movimento menor que este valor será ignorado
# Valores menores = mais sensível a pequenos movimentos
# Valores maiores = ignora movimentos pequenos
# Recomendado: 5 - 20
MOVEMENT_THRESHOLD = 10

# ============================================================================
# CONFIGURAÇÕES DE GRAVAÇÃO
# ============================================================================

# Diretório onde os vídeos serão salvos
RECORDINGS_DIR = "recordings"

# Codec para gravação de vídeo
# 'XVID' - boa qualidade e compatibilidade
# 'MJPG' - boa qualidade, arquivos maiores
# 'mp4v' - compatível com MP4
VIDEO_CODEC = 'XVID'

# FPS para gravação (frames por segundo)
RECORDING_FPS = 20.0

# Extensão do arquivo de vídeo
VIDEO_EXTENSION = '.avi'

# Incluir timestamp no nome do arquivo
# True = video_2025-01-15_14-30-45.avi
# False = video_001.avi, video_002.avi, etc.
USE_TIMESTAMP_IN_FILENAME = True

# ============================================================================
# CONFIGURAÇÕES DE INTERFACE
# ============================================================================

# Cores da interface (formato BGR do OpenCV)
COLOR_PRIMARY = (100, 255, 100)      # Verde claro
COLOR_SECONDARY = (255, 200, 100)    # Azul claro
COLOR_WARNING = (0, 165, 255)        # Laranja
COLOR_ERROR = (0, 0, 255)            # Vermelho
COLOR_SUCCESS = (0, 255, 0)          # Verde
COLOR_TEXT = (255, 255, 255)         # Branco
COLOR_BACKGROUND = (40, 40, 40)      # Cinza escuro

# Espessura das linhas e textos
LINE_THICKNESS = 2
TEXT_THICKNESS = 2

# Tamanho da fonte
FONT_SCALE_LARGE = 0.8
FONT_SCALE_MEDIUM = 0.7
FONT_SCALE_SMALL = 0.6

# ============================================================================
# CONFIGURAÇÕES AVANÇADAS
# ============================================================================

# Aplicar equalização de histograma
# Melhora detecção em ambientes com iluminação irregular
USE_HISTOGRAM_EQUALIZATION = True

# Aplicar filtro Gaussiano
# Reduz ruído na imagem
USE_GAUSSIAN_BLUR = True

# Tamanho do kernel do filtro Gaussiano
GAUSSIAN_KERNEL_SIZE = (5, 5)

# Espelhar vídeo horizontalmente
# True = efeito espelho (mais natural)
# False = imagem normal
MIRROR_VIDEO = True
