import cv2
import numpy as np
import matplotlib.pyplot as plt

def process_weld_porosity(image_path, roi_polygon_pts=None):
    # 1. Baca Citra
    img = cv2.imread(r"The Welding Defect Dataset\test\images\bad_weld_vid277_jpeg_jpg.rf.0e6aafa2605c842edfaedaba06ded02c.jpg")
    if img is None:
        raise FileNotFoundError(f"Citra {image_path} tidak ditemukan. Pastikan file berada di direktori yang benar.")
    
    # Konversi ke Grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    h, w = gray.shape
    
    # 2. Definisikan ROI Las (Menggunakan Poligon Presisi)
    roi_mask = np.zeros((h, w), dtype=np.uint8)
    
    if roi_polygon_pts is not None:
        # Menggunakan koordinat poligon yang diberikan oleh pengguna
        pts = np.array(roi_polygon_pts, dtype=np.int32).reshape((-1, 1, 2))
        cv2.fillPoly(roi_mask, [pts], 255)
    else:
        # Fallback default (misal rectangle 80% tengah) jika titik poligon tidak dimasukkan
        roi_mask[int(h*0.2):int(h*0.8), int(w*0.1):int(w*0.9)] = 255

    total_weld_pixels = cv2.countNonZero(roi_mask)

    # 3. Peningkatan Kontras Lokal (CLAHE)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(gray)
    
    # Reduksi Derau
    blurred = cv2.GaussianBlur(enhanced, (5, 5), 0)
    
    # 4. Segmentasi Pori menggunakan Adaptive Thresholding
    thresh = cv2.adaptiveThreshold(
        blurred, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
        cv2.THRESH_BINARY_INV, 15, 5
    )
    
    # Terapkan ROI mask Poligon
    thresh_roi = cv2.bitwise_and(thresh, thresh, mask=roi_mask)

    # 5. Operasi Morfologi (Cleaning Noise)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    cleaned = cv2.morphologyEx(thresh_roi, cv2.MORPH_OPEN, kernel)

    # 6. Analisis Komponen Terhubung & Filter Ukuran Pori
    contours, _ = cv2.findContours(cleaned, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    mask_pori = np.zeros_like(gray)
    total_pore_pixels = 0
    
    min_area = 5    # Batas minimum ukuran pori (piksel)
    max_area = 400  # Batas maksimum ukuran pori (piksel)

    for cnt in contours:
        area = cv2.contourArea(cnt)
        if min_area <= area <= max_area:
            cv2.drawContours(mask_pori, [cnt], -1, 255, -1)
            total_pore_pixels += area

    # 7. Kalkulasi Rasio Pori (%)
    rasio_pori = (total_pore_pixels / total_weld_pixels) * 100 if total_weld_pixels > 0 else 0

    # 8. Visualisasi Hasil Overlay pada Citra Asli
    result_overlay = img.copy()
    
    # Gambar garis tepi poligon ROI (Warna Hijau) sebagai acuan visual area inspeksi
    if roi_polygon_pts is not None:
        cv2.polylines(result_overlay, [pts], isClosed=True, color=(0, 255, 0), thickness=2)
        
    # Tandai pori dengan warna Merah
    result_overlay[mask_pori == 255] = [0, 0, 255]

    print(f"Total Area Las ROI (Piksel): {total_weld_pixels}")
    print(f"Total Area Pori (Piksel)    : {total_pore_pixels}")
    print(f"Rasio Area Pori            : {rasio_pori:.4f}%")

    return result_overlay, mask_pori, rasio_pori, roi_mask

# ==============================================================================
# EKSEKUSI PROGRAM
# ==============================================================================
try:
    # Tentukan titik-titik poligon presisi mengikuti alur sambungan las (X, Y)
    # Silakan sesuaikan titik (x, y) ini dengan gambar Anda
    polygon_roi = [
        [100, 150],  # Titik 1
        [500, 140],  # Titik 2
        [520, 350],  # Titik 3
        [80, 360]    # Titik 4
    ]

    overlay_img, mask, ratio, roi_mask = process_weld_porosity('TESTING1.jpg', roi_polygon_pts=polygon_roi)
    
    # Simpan hasil output
    cv2.imwrite('hasil_overlay.jpg', overlay_img)
    cv2.imwrite('mask_pori.jpg', mask)
    cv2.imwrite('roi_mask.jpg', roi_mask)
    
    print("Pengolahan citra berhasil diselesaikan!")

except Exception as e:
    print(f"Terjadi kesalahan: {e}")