import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

class UIDrawer:
    def __init__(self):
        self.emotion_to_emoji = {
            'angry': '😠',
            'disgust': '🤢',
            'fear': '😨',
            'happy': '😄',
            'sad': '😢',
            'surprise': '😲',
            'neutral': '😐'
        }
        self.emoji_font = self._load_emoji_font()

    def _load_emoji_font(self):
        try:
            return ImageFont.truetype("seguiemj.ttf", 64)
        except IOError:
            return ImageFont.load_default()

    def _put_emoji(self, frame, text, x, y):
        try:
            # Convertir de OpenCV a PIL para poder dibujar emojis
            img_pil = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            draw = ImageDraw.Draw(img_pil)
            draw.text((x, y), text, font=self.emoji_font, fill=(0, 0, 0), stroke_width=2, stroke_fill=(255, 255, 255))
            return cv2.cvtColor(np.array(img_pil), cv2.COLOR_RGB2BGR)
        except Exception:
            return frame

    def draw_face_info(self, frame, faces_data):
        """Dibuja rectángulos, emociones (emojis), edad y género sobre el frame."""
        for res in faces_data:
            if 'region' in res and 'dominant_emotion' in res:
                region = res['region']
                x, y, w, h = region.get('x', 0), region.get('y', 0), region.get('w', 0), region.get('h', 0)
                
                # Solo si se detectó un rostro real
                if w > 0 and h > 0 and (w * h) > 1000:
                    # Dibujar rectángulo alrededor del rostro
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    
                    # Obtener emoción y emoji correspondiente
                    emotion = res['dominant_emotion']
                    emoji = self.emotion_to_emoji.get(emotion, '😐')
                    
                    # Obtener edad y género
                    age = res.get('age', '?')
                    gender = res.get('dominant_gender', '?')
                    
                    # Traducir género al español
                    if str(gender).lower() == 'man':
                        gender_es = 'Hombre'
                    elif str(gender).lower() == 'woman':
                        gender_es = 'Mujer'
                    else:
                        gender_es = str(gender)
                    
                    # Colocar el texto de edad y género debajo del rectángulo
                    info_text = f"{age} anos, {gender_es}"
                    cv2.putText(frame, info_text, (x, y + h + 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                    
                    # Colocar el emoji sobre el rostro
                    frame = self._put_emoji(frame, emoji, x, y - 70)
        
        return frame
