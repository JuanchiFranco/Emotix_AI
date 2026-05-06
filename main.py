import cv2
from core.face_analyzer import FaceAnalyzer
from core.ui_drawer import UIDrawer

def main():
    # Inicializar módulos
    analyzer = FaceAnalyzer()
    drawer = UIDrawer()

    # Iniciar captura de video (0 = webcam)
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not cap.isOpened():
        print("Error: No se pudo abrir la cámara.")
        return

    print("Cámara iniciada. Presiona ESC para salir.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Efecto espejo
        frame = cv2.flip(frame, 1)

        # Iniciar análisis asíncrono en este frame
        analyzer.analyze_frame_async(frame)

        # Obtener los últimos resultados disponibles
        faces_data = analyzer.get_results()

        # Dibujar la información en el frame
        frame = drawer.draw_face_info(frame, faces_data)

        # Mostrar video
        cv2.imshow("Detector de Emociones", frame)

        # Salir con ESC
        if cv2.waitKey(1) == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()