#!/usr/bin/env python3
"""
Skrip pengujian sederhana untuk memeriksa apakah sistem scraper berfungsi
"""

import sys
import os
sys.path.append('.')

from config import Env
from console import Console
from utils import save_to_csv

def test_config():
    """Test konfigurasi"""
    Console.log("🔍 Mengujikan konfigurasi...")
    
    if Env.FACEBOOK_ACCOUNTS:
        Console.success(f"✅ Ditemukan {len(Env.FACEBOOK_ACCOUNTS)} akun")
        for i, acc in enumerate(Env.FACEBOOK_ACCOUNTS):
            Console.log(f"   Akun {i+1}: {acc['email']}")
    else:
        Console.error("❌ Tidak ada akun ditemukan")
        return False
    
    return True

def test_csv_saving():
    """Test fungsi penyimpanan CSV"""
    Console.log("🔍 Mengujikan fungsi penyimpanan CSV...")
    
    # Data uji
    test_posts = [
        {"text": "Ini adalah postingan uji pertama", "emotion": "positive"},
        {"text": "Ini adalah postingan uji kedua", "emotion": "neutral"},
        {"text": "Ini adalah postingan uji ketiga", "emotion": "negative"}
    ]
    
    try:
        # Test menyimpan ke file baru
        save_to_csv(test_posts, "test_output.csv")
        Console.success("✅ Fungsi penyimpanan CSV berhasil")
        
        # Test menambahkan ke file yang ada
        additional_posts = [
            {"text": "Postingan tambahan pertama", "emotion": "positive"},
            {"text": "Postingan tambahan kedua", "emotion": "negative"}
        ]
        save_to_csv(additional_posts, "test_output.csv", mode="a")
        Console.success("✅ Fungsi penambahan CSV berhasil")
        
        # Hapus file uji
        if os.path.exists("test_output.csv"):
            os.remove("test_output.csv")
            
        return True
    except Exception as e:
        Console.error(f"❌ Error pada fungsi penyimpanan CSV: {e}")
        return False

def main():
    """Fungsi utama untuk menjalankan semua test"""
    Console.log("🧪 Menjalankan test sistem scraper...")
    Console.log("=" * 50)
    
    tests = [
        test_config,
        test_csv_saving
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        Console.log("-" * 30)
    
    Console.log(f"🏁 Hasil test: {passed}/{total} test berhasil")
    
    if passed == total:
        Console.success("✅ Semua test berhasil!")
        return True
    else:
        Console.error("❌ Beberapa test gagal!")
        return False

if __name__ == "__main__":
    main()