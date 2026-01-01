"""
AutoFace Tracker - Sistema de Rastreamento Facial em Tempo Real

Este programa detecta e rastreia rostos usando a webcam, com opção de
gravar as sessões de rastreamento para análise posterior.

Autor: AutoFace Tracker Project
Licença: MIT
"""

import cv2
import time
import os
from datetime import datetime
import numpy as np
from config import *


class FaceTracker:
    """
    Classe principal para rastreamento facial com gravação.
    """

    def __init__(self):
        """Inicializa o sistema de rastreamento."""
        # Carrega o classificador Haar Cascade para detecção de rostos
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )

        # Variáveis de controle
        self.prev_center = None  # Posição anterior do centro do rosto
        self.prev_time = time.time()

        # Variáveis de gravação
        self.is_recording = False
        self.video_writer = None
        self.recording_start_time = None

        # Cria diretório de gravações se não existir
        if not os.path.exists(RECORDINGS_DIR):
            os.makedirs(RECORDINGS_DIR)

        # Inicializa câmera
        self.camera = self._init_camera()

        print("\n" + "="*60)
        print("🎯 AutoFace Tracker - Sistema Iniciado")
        print("="*60)
        print(f"Câmera: {'Conectada' if self.camera.isOpened() else 'Desconectada'}")
        print(f"Gravações salvas em: {RECORDINGS_DIR}/")
        print("\nControles:")
        print("  [R] - Iniciar/Parar gravação")
        print("  [Q] ou [ESC] - Sair do programa")
        print("="*60 + "\n")

    def _init_camera(self):
        """Inicializa e configura a webcam."""
        cap = cv2.VideoCapture(0)

        if not cap.isOpened():
            print("❌ ERRO: Não foi possível acessar a câmera.")
            exit(1)

        # Configura resolução
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

        return cap

    def _generate_filename(self):
        """Gera nome de arquivo para gravação."""
        if USE_TIMESTAMP_IN_FILENAME:
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            return os.path.join(RECORDINGS_DIR, f"tracking_{timestamp}{VIDEO_EXTENSION}")
        else:
            # Encontra próximo número disponível
            i = 1
            while True:
                filename = os.path.join(RECORDINGS_DIR, f"tracking_{i:03d}{VIDEO_EXTENSION}")
                if not os.path.exists(filename):
                    return filename
                i += 1

    def _start_recording(self):
        """Inicia gravação do vídeo."""
        if self.is_recording:
            return

        filename = self._generate_filename()
        fourcc = cv2.VideoWriter_fourcc(*VIDEO_CODEC)
        self.video_writer = cv2.VideoWriter(
            filename,
            fourcc,
            RECORDING_FPS,
            (FRAME_WIDTH, FRAME_HEIGHT)
        )

        if self.video_writer.isOpened():
            self.is_recording = True
            self.recording_start_time = time.time()
            print(f"🔴 Gravação iniciada: {filename}")
        else:
            print("❌ Erro ao iniciar gravação")

    def _stop_recording(self):
        """Para gravação do vídeo."""
        if not self.is_recording:
            return

        if self.video_writer:
            self.video_writer.release()
            duration = time.time() - self.recording_start_time
            print(f"⏹️  Gravação parada. Duração: {duration:.1f}s")

        self.is_recording = False
        self.video_writer = None
        self.recording_start_time = None

    def _preprocess_frame(self, frame):
        """Pré-processa o frame para melhorar a detecção."""
        # Converte para escala de cinza
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Aplica equalização de histograma se habilitado
        if USE_HISTOGRAM_EQUALIZATION:
            gray = cv2.equalizeHist(gray)

        # Aplica filtro Gaussiano se habilitado
        if USE_GAUSSIAN_BLUR:
            gray = cv2.GaussianBlur(gray, GAUSSIAN_KERNEL_SIZE, 0)

        return gray

    def _detect_faces(self, gray_frame):
        """Detecta rostos no frame processado."""
        faces = self.face_cascade.detectMultiScale(
            gray_frame,
            scaleFactor=SCALE_FACTOR,
            minNeighbors=MIN_NEIGHBORS,
            minSize=MIN_FACE_SIZE,
            flags=cv2.CASCADE_SCALE_IMAGE
        )
        return faces

    def _draw_modern_interface(self, frame, face_detected, movement):
        """Desenha interface moderna e minimalista."""
        h, w = frame.shape[:2]

        # Painel superior com fundo semi-transparente
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (w, 120), COLOR_BACKGROUND, -1)
        frame = cv2.addWeighted(overlay, 0.7, frame, 0.3, 0)

        # Status de detecção
        if face_detected:
            status_text = "✅ Rosto Detectado"
            status_color = COLOR_SUCCESS
        else:
            status_text = "❌ Nenhum Rosto"
            status_color = COLOR_ERROR

        cv2.putText(frame, status_text, (20, 35),
                   cv2.FONT_HERSHEY_SIMPLEX, FONT_SCALE_MEDIUM, status_color, TEXT_THICKNESS)

        if face_detected:
            # Movimento detectado
            movement_text = f"Movimento: {movement}"
            cv2.putText(frame, movement_text, (20, 70),
                       cv2.FONT_HERSHEY_SIMPLEX, FONT_SCALE_SMALL, COLOR_SECONDARY, TEXT_THICKNESS)

        # Status de gravação
        if self.is_recording:
            recording_time = time.time() - self.recording_start_time
            rec_text = f"🔴 REC {recording_time:.1f}s"
            cv2.putText(frame, rec_text, (20, 100),
                       cv2.FONT_HERSHEY_SIMPLEX, FONT_SCALE_MEDIUM, (0, 0, 255), TEXT_THICKNESS)

        # Painel inferior direito
        fps = 1.0 / (time.time() - self.prev_time) if self.prev_time else 0
        self.prev_time = time.time()

        # FPS
        fps_text = f"FPS: {fps:.1f}"
        cv2.putText(frame, fps_text, (w - 150, h - 50),
                   cv2.FONT_HERSHEY_SIMPLEX, FONT_SCALE_SMALL, COLOR_TEXT, TEXT_THICKNESS)

        # Instruções
        if not self.is_recording:
            hint_text = "[R] Gravar"
        else:
            hint_text = "[R] Parar"
        cv2.putText(frame, hint_text, (w - 180, h - 25),
                   cv2.FONT_HERSHEY_SIMPLEX, FONT_SCALE_SMALL, COLOR_WARNING, TEXT_THICKNESS)

        return frame

    def run(self):
        """Loop principal do programa."""
        while True:
            # Captura frame da câmera
            ret, frame = self.camera.read()
            if not ret:
                print("❌ Falha ao capturar frame da câmera.")
                break

            # Espelha horizontalmente se configurado
            if MIRROR_VIDEO:
                frame = cv2.flip(frame, 1)

            # Pré-processa e detecta rostos
            gray = self._preprocess_frame(frame)
            faces = self._detect_faces(gray)

            # Variáveis de controle
            movement_direction = "Nenhum"
            face_detected = len(faces) > 0

            if face_detected:
                # Seleciona o maior rosto detectado
                face = max(faces, key=lambda rect: rect[2] * rect[3])
                x, y, w, h = face

                # Desenha retângulo ao redor do rosto
                cv2.rectangle(frame, (x, y), (x + w, y + h), COLOR_PRIMARY, LINE_THICKNESS)

                # Calcula centro do rosto
                cx, cy = x + w // 2, y + h // 2
                cv2.circle(frame, (cx, cy), 5, COLOR_SECONDARY, -1)

                # Detecta movimento se houver posição anterior
                if self.prev_center is not None:
                    dx = cx - self.prev_center[0]  # Movimento horizontal

                    # Verifica se o movimento excede o threshold
                    if abs(dx) > MOVEMENT_THRESHOLD:
                        if dx > 0:
                            movement_direction = f"Direita ({int(dx)}px)"
                        else:
                            movement_direction = f"Esquerda ({int(abs(dx))}px)"

                        # Desenha seta de movimento
                        cv2.arrowedLine(frame, self.prev_center, (cx, cy),
                                       COLOR_SECONDARY, LINE_THICKNESS, tipLength=0.3)
                    else:
                        movement_direction = "Estacionário"
                else:
                    movement_direction = "Inicializando"

                # Atualiza posição anterior
                self.prev_center = (cx, cy)
            else:
                # Nenhum rosto detectado - reseta rastreamento
                self.prev_center = None

            # Desenha interface moderna
            frame = self._draw_modern_interface(frame, face_detected, movement_direction)

            # Grava frame se estiver gravando
            if self.is_recording and self.video_writer:
                self.video_writer.write(frame)

            # Exibe o frame
            cv2.imshow("AutoFace Tracker", frame)

            # Verifica teclas pressionadas
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q') or key == 27:  # 'q' ou ESC
                print("\n👋 Encerrando o programa...")
                break
            elif key == ord('r') or key == ord('R'):  # 'r' ou 'R'
                if self.is_recording:
                    self._stop_recording()
                else:
                    self._start_recording()

        # Limpeza
        self.cleanup()

    def cleanup(self):
        """Libera recursos ao encerrar."""
        # Para gravação se estiver ativa
        if self.is_recording:
            self._stop_recording()

        self.camera.release()
        cv2.destroyAllWindows()

        print("✅ Programa encerrado com sucesso")


if __name__ == "__main__":
    # Cria e executa o rastreador
    tracker = FaceTracker()
    tracker.run()
