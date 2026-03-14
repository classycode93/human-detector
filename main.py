
import argparse
from utils.hog_model import get_hog_detector
from src.camera_detect import detect_by_camera
from src.video_detect import detect_by_video
from src.image_detect import detect_by_image

def args_parser():
    parser = argparse.ArgumentParser()
    parser.add_argument("-v","--video", help="Path to video file")
    parser.add_argument("-i","--image", help="Path to image file")
    parser.add_argument("-c","--camera", action="store_true", help="Use webcam")
    return parser.parse_args()

def main():
    args = args_parser()
    hog = get_hog_detector()

    if args.camera:
        detect_by_camera(hog)
    elif args.video:
        detect_by_video(args.video, hog)
    elif args.image:
        detect_by_image(args.image, hog)
    else:
        print("Provide input source")

if __name__ == "__main__":
    main()
