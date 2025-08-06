import supervision as sv
import cv2
from ultralytics import YOLO
import numpy as np
import argparse

def parse_args():
    parser = argparse.ArgumentParser(description='Gerçek zamanlı bitki hastalıkları tespit scripti')
    parser.add_argument('--device', type=int, default=0, help='Kamera aygıt numarası (varsayılan: 0)')
    parser.add_argument('--conf', type=float, default=0.25, help='Güven eşiği (varsayılan: 0.25)')
    return parser.parse_args()

def main():
    args = parse_args()
    
    # Initialize the webcam
    cap = cv2.VideoCapture(args.device)
    if not cap.isOpened():
        print("Hata: Kamera açılamadı.")
        exit()

    # Load the model
    model = YOLO("models/best.pt")

    box_annotator = sv.BoxAnnotator(
        thickness=2,
        text_thickness=2,
        text_scale=1
    )

    print("Çıkmak için 'q' tuşuna basın...")

    while True:
        # Capture frame-by-frame
        ret, frame = cap.read()
        if not ret:
            print("Hata: Görüntü alınamadı")
            break

        # Run YOLOv8 inference on the frame
        results = model(frame, conf=args.conf)
        
        for result in results:
            detections = sv.Detections.from_yolov8(result)
            
            # Etiketleri oluştur
            labels = [
                f"{model.names[class_id]} {confidence:0.2f}"
                for _, confidence, class_id, _
                in detections
            ]
            
            # Görüntüyü açıklama ile işaretle
            frame = box_annotator.annotate(
                scene=frame, 
                detections=detections, 
                labels=labels
            )

        # Display the resulting frame
        cv2.imshow("Bitki Hastalığı Tespiti", frame)

        # Break the loop if 'q' is pressed
        if cv2.waitKey(1) == ord("q"):
            break

    # Release resources and close windows
    cap.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    main()