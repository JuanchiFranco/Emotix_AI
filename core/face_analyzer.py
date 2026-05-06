import threading
from deepface import DeepFace

class FaceAnalyzer:
    def __init__(self):
        self.current_faces = []
        self._analysis_thread = None

    def analyze_frame_async(self, frame):
        """Inicia el análisis en un hilo separado si no hay uno corriendo."""
        if self._analysis_thread is None or not self._analysis_thread.is_alive():
            # Pasamos una copia del frame para evitar problemas de concurrencia
            frame_copy = frame.copy()
            self._analysis_thread = threading.Thread(target=self._analyze_worker, args=(frame_copy,))
            self._analysis_thread.start()

    def _analyze_worker(self, frame):
        try:
            results = DeepFace.analyze(
                frame, 
                actions=['emotion', 'age', 'gender'], 
                enforce_detection=False, 
                silent=True
            )
            self.current_faces = results if isinstance(results, list) else [results]
        except Exception as e:
            pass

    def get_results(self):
        """Retorna los resultados del último análisis completado."""
        return self.current_faces
