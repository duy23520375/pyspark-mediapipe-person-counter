import cv2
import json
import time
from tcp_example import connectTCP

def main():
    tcp_connection = connectTCP()
    cap = cv2.VideoCapture(0)

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Camera - Sender (Nhan Q de thoat)", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_resized = cv2.resize(frame_rgb, (800, 400))
        
        image_list = frame_resized.tolist()

        payload = {
            "timestamp": str(time.time()),
            "image": image_list
        }
        
        message = json.dumps(payload) + "\n"
        
        try:
            tcp_connection.send(message.encode('utf-8'))
            time.sleep(0.5) 
        except BrokenPipeError:
            print("Connection closed by receiver.")
            break
        except Exception as error_message:
            print(f"Lỗi: {error_message}")
            break

    cap.release()
    cv2.destroyAllWindows()
    tcp_connection.close()

if __name__ == "__main__":
    main()