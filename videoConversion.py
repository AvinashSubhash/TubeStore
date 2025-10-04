import cv2
import numpy as np
import os

# ==========================
# CONFIG
# ==========================
USE_MJPG = True  # Use MJPG (visually lossless) for local tests. Set to False to use mp4v.
FRAME_SIZE = (128, 128)
FPS = 30

# ==========================
# HELPERS
# ==========================
def _bits_str_to_array(bits: str) -> np.ndarray:
    """
    Convert a binary string ('0101...') into a NumPy array of 0/1 (uint8).
    Avoids converting ASCII characters ('0'->48, '1'->49).
    """
    return np.frombuffer(bits.encode("ascii"), dtype=np.uint8) - ord("0")


def _parse_meta_from_name(video_path: str):
    """
    Extract metadata (difference and extension) from the video filename.
    Example: name-Video-1234-pdf.mp4 -> (name, pdf, 1234)
    """
    base = os.path.splitext(os.path.basename(video_path))[0]  # strip .mp4/.avi
    parts = base.split("-")
    # Expected format: [..., "Video", difference, ext]
    if len(parts) < 4 or parts[-3] != "Video":
        raise ValueError(f"Filename does not contain expected metadata: {video_path}")
    difference = int(parts[-2])
    ext = parts[-1]
    filename_wo_ext = "-".join(parts[:-3])  # supports names with hyphens
    return filename_wo_ext, ext, difference

# ==========================
# MAIN FUNCTIONS
# ==========================
def binaryToVideo(cache, path):
    """
    Convert a binary string into a video where each bit is represented by one pixel.
    cache: [binary_string, file_extension]
    path: original file path
    """
    binary_data, ext = cache
    filename_wo_ext = os.path.splitext(os.path.basename(path))[0]

    # Convert bits to a 0/1 array
    arr = _bits_str_to_array(binary_data)
    size = len(arr)

    width, height = FRAME_SIZE
    bits_per_frame = width * height
    frames = int(np.ceil(size / bits_per_frame))
    difference = frames * bits_per_frame - size

    if difference > 0:
        arr = np.pad(arr, (0, difference), mode="constant", constant_values=0)

    arr = arr.reshape(frames, height, width).astype(np.uint8)

    # Ensure output folders exist
    os.makedirs("output/videos", exist_ok=True)

    # Define output path
    if USE_MJPG:
        fourcc = cv2.VideoWriter_fourcc(*'MJPG')
        out_name = os.path.join("output/videos", f"{filename_wo_ext}-Video-{difference}-{ext}.avi")
    else:
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out_name = os.path.join("output/videos", f"{filename_wo_ext}-Video-{difference}-{ext}.mp4")

    out = cv2.VideoWriter(out_name, fourcc, FPS, (width, height))
    white = np.array([255, 255, 255], dtype=np.uint8)

    for i in range(frames):
        img = np.zeros((height, width, 3), dtype=np.uint8)
        mask = arr[i] == 1
        img[mask] = white
        out.write(img)

    out.release()
    print(f"[✅] Video generated: {out_name}")
    return [difference, ext]


def videoToBinary(video_path):
    """
    Convert a binary video back into a binary string.
    Returns [filename.ext, bits]
    """
    fname, ext, difference = _parse_meta_from_name(video_path)
    cap = cv2.VideoCapture(video_path)
    bits = []

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        _, bw = cv2.threshold(gray, 127, 1, cv2.THRESH_BINARY)
        bits.extend(bw.ravel().tolist())

    cap.release()
    print(f"[ℹ️] Frames read: {len(bits) // (FRAME_SIZE[0] * FRAME_SIZE[1])}")

    if difference > 0:
        bits = bits[:-difference]

    bitstr = ''.join('1' if b else '0' for b in bits)
    print(f"[✅] Binary data recovered. Length: {len(bitstr)} bits")
    # Ensure output folder for recovered files exists
    os.makedirs("output/recovered", exist_ok=True)

    # Recovered file path (will be written later by binaryToFile)
    recovered_path = os.path.join("output/recovered", f"{fname}.{ext}")
    return [recovered_path, bitstr]
