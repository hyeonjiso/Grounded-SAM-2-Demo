import cv2
import os
import argparse

def main():

    parser = argparse.ArgumentParser()
    parser.add_argument("--video_dir", type=str, default="./sample_data")
    parser.add_argument("--video_name", type=str, required=True)
    parser.add_argument("--output_dir", type=str, default="./notebooks/videos")
    args = parser.parse_args()


    video_path = os.path.join(args.video_dir, f"{args.video_name}.mp4")
    frame_dir = os.path.join(args.output_dir, args.video_name)

    os.makedirs(frame_dir, exist_ok=True)

    cap = cv2.VideoCapture(video_path)
    frame_idx = 0

    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            break
        cv2.imwrite(os.path.join(frame_dir, f"{frame_idx}.jpg"), frame)
        frame_idx += 1

    cap.release()
    print(f"저장 완료: {frame_dir}")

if __name__ == "__main__":
    main()