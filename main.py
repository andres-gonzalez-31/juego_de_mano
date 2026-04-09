import cv2
import mediapipe as mp

# Importación directa forzada para evitar el AttributeError
try:
    # Intentamos la ruta que suele funcionar cuando falla mp.solutions
    from mediapipe.python.solutions import hands as mp_hands
    from mediapipe.python.solutions import drawing_utils as mp_draw
    print("✅ Cargado por ruta directa")
except:
    # Si no, intentamos la ruta estándar
    import mediapipe.solutions.hands as mp_hands
    import mediapipe.solutions.drawing_utils as mp_draw
    print("✅ Cargado por ruta estándar")

def main():
    cap = cv2.VideoCapture(0)
    
    # Motor de detección
    with mp_hands.Hands(
        static_image_mode=False,
        max_num_hands=1,
        min_detection_confidence=0.7) as hands:

        while cap.isOpened():
            success, frame = cap.read()
            if not success: break

            frame = cv2.flip(frame, 1)
            results = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

            msg = "Muestra tu mano"

            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                    
                    # Lógica de dedos
                    lm = hand_landmarks.landmark
                    # Puntas: 8, 12, 16, 20
                    puntas = [8, 12, 16, 20]
                    dedos = [lm[p].y < lm[p-2].y for p in puntas]
                    
                    abiertos = dedos.count(True)
                    if abiertos == 4: msg = "PAPEL 🤚"
                    elif abiertos == 2 and dedos[0] and dedos[1]: msg = "TIJERAS ✌️"
                    elif abiertos == 0: msg = "PIEDRA ✊"

            cv2.rectangle(frame, (0,0), (300, 70), (0,0,0), -1)
            cv2.putText(frame, msg, (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.imshow('PROYECTO DANIEL', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'): break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()